// SPDX-License-Identifier: Apache-2.0
package dns

import (
	"context"
	"errors"
	"testing"
	"time"

	"github.com/miekg/dns"
)

type cageWriter struct {
	dns.ResponseWriter
	msg *dns.Msg
	ctx context.Context
}

func (w *cageWriter) WriteMsg(m *dns.Msg) error { w.msg = m; return nil }
func (w *cageWriter) Context() context.Context { return w.ctx }

func TestCageDNSFailureDoesNotUseHostResolver(t *testing.T) {
	q := new(dns.Msg)
	q.SetQuestion("example.com.", dns.TypeA)
	w := &cageWriter{}
	// A nil upstream would panic if the ordinary resolver path were used.
	h := &dnsHandler{exchange: func(context.Context, *dns.Msg) (*dns.Msg, error) { return nil, errors.New("proxy down") }}
	h.handle(w, q, dns.MaxMsgSize)
	if w.msg == nil || w.msg.Rcode != dns.RcodeServerFailure {
		t.Fatal("expected fail-closed SERVFAIL")
	}
}

func TestCageDNSPassesResponseContextToExchange(t *testing.T) {
	ctx, cancel := context.WithCancel(context.Background())
	w := &cageWriter{ctx: ctx}
	started := make(chan struct{})
	finished := make(chan error, 1)
	h := &dnsHandler{exchange: func(ctx context.Context, _ *dns.Msg) (*dns.Msg, error) {
		close(started)
		<-ctx.Done()
		finished <- ctx.Err()
		return nil, ctx.Err()
	}}
	q := new(dns.Msg)
	q.SetQuestion("example.com.", dns.TypeA)
	done := make(chan struct{})
	go func() { h.handle(w, q, dns.MaxMsgSize); close(done) }()
	select {
	case <-started:
	case <-time.After(time.Second):
		t.Fatal("DNS exchange did not start")
	}
	cancel()
	select {
	case <-done:
	case <-time.After(time.Second):
		t.Fatal("DNS exchange did not stop after request cancellation")
	}
	select {
	case err := <-finished:
		if !errors.Is(err, context.Canceled) { t.Fatalf("exchange context: %v", err) }
	default:
		t.Fatal("exchange did not observe cancellation")
	}
	if w.msg == nil || w.msg.Rcode != dns.RcodeServerFailure { t.Fatal("expected SERVFAIL after cancellation") }
}

func TestCageDNSBoundsUDPExchangeWithoutClientContext(t *testing.T) {
	w := &cageWriter{}
	h := &dnsHandler{exchange: func(ctx context.Context, _ *dns.Msg) (*dns.Msg, error) {
		<-ctx.Done()
		return nil, ctx.Err()
	}}
	q := new(dns.Msg)
	q.SetQuestion("example.com.", dns.TypeA)
	started := time.Now()
	h.handle(w, q, dns.MaxMsgSize)
	if elapsed := time.Since(started); elapsed > dnsOperationTimeout+500*time.Millisecond {
		t.Fatalf("unbounded DNS operation: %s", elapsed)
	}
	if w.msg == nil || w.msg.Rcode != dns.RcodeServerFailure { t.Fatal("expected bounded SERVFAIL") }
}
