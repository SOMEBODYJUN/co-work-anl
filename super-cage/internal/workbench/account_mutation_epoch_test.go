package workbench

import (
	"context"
	"errors"
	"testing"
)

func TestValidateAccountMutationRejectsCancelledEpoch(t *testing.T) {
	s := testServer(t)
	epoch, unlocked := s.account.access()
	if !unlocked || epoch == nil {
		t.Fatal("test server must start with an unlocked account epoch")
	}
	ctx := context.WithValue(context.Background(), accountEpochKey{}, epoch)
	if err := s.validateAccountMutation(ctx); err != nil {
		t.Fatalf("fresh epoch rejected: %v", err)
	}
	s.account.lock()
	if err := s.validateAccountMutation(ctx); !errors.Is(err, errClaudeAccessLost) {
		t.Fatalf("cancelled epoch error = %v, want account access loss", err)
	}
}
