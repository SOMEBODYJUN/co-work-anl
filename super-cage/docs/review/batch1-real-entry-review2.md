# Batch 1 real-entry review 2

Date: 2026-12-19  
Scope: the current uncommitted Batch 1 diff in `internal/workbench/account_store.go`, `server.go`, `session_metadata.go`, `operation_contract.go`, and `operation_contract_test.go`.  
Method: changed-path static review and focused test-source review only. I did not modify product code or run old tests.

## Decision

**NO-MERGE.** The session-metadata adapter is a real Batch 1 entry and the previous account-mutex deadlock pattern is removed. The new focused tests describe the intended admission, pre-effect, post-write, epoch, idempotency, and unknown paths. The implementation still lacks durable request/result recovery and has request-identity and current-generation gaps that prevent a merge sign-off.

## Checks completed

### Mutex/deadlock fix

`updateSessionMetadata` no longer holds `s.account.mu` while entering the operation lock or while calling other operation code. The authorization check at the real write path takes and releases `account.mu` immediately around `mobileAuthorized`. `admitSessionMetadataOperation` also releases `account.mu` before creating the lease. This removes the earlier self-deadlock caused by a deferred account unlock. The post-write fault hook calls `account.lock()` without an account mutex already held, so the new unknown test does not reintroduce that inversion.

### Three operation boundaries

The real mobile and terminal metadata path now has the intended boundaries.

1. `admitSessionMetadataOperation` reads the server account snapshot, requires the current unlock context, and creates the immutable operation and bounded lease.
2. `checkBatch1Operation` runs after admission and again immediately before `writePrivate`, after the in-memory record has been prepared but before durable bytes are written.
3. After `writePrivate`, the same operation, epoch signal, generations, request context, and lease are checked before catalog update and confirmed result caching.

The extra check before taking `s.op` is harmless and narrows the time spent waiting on the operation lock. `currentBatch1Operation` compares both the opaque epoch ID and the cancellation context, and `OperationContext.checkAt` checks request cancellation and lease revocation.

### Unknown after write

`batch1SessionMetadataAfterWrite` is invoked after `writePrivate` and before catalog/result commit. If it locks the account, the result is stored as `OperationUnknown`, the durable record is left in place, and the HTTP adapter returns a 409 result envelope without a payload. `TestBatch1SessionMetadataUnknownAfterWrite` checks those facts. This is the correct direction for a write whose final authority cannot be proven.

### Idempotency

`operationRegistry` serializes concurrent duplicate keys and returns the cached confirmed snapshot for a later duplicate. `TestBatch1SessionMetadataRequestIsIdempotent` verifies that a second call with the same request context does not write its different title. The mobile HTTP handler maps `Idempotency-Key` into that request context, and both HTTP handlers map operation outcomes to a structured response.

### Account epoch

`setKey` issues a fresh opaque `epochID` and cancellation context. `lock` cancels the old context, clears the key and ID, and `currentBatch1Operation` rejects the old pair. The focused epoch test verifies rejection after lock. A caller-provided string cannot replace the server snapshot because admission obtains the ID and signal from `s.account` and compares the request's context value to that signal.

### Changed-path boundary

The diff is limited to the account epoch bridge, `Server` Batch 1 fields, session metadata wiring, the new operation contract, its focused tests, and this review. A static scan found no new `EgressPolicy`, proxy/DNS/Wintun, Tailnet, `FocusManager`, `FileTransaction`, or `ProcessOwner` implementation. The scope stays within the requested real-entry contract.

## Merge blockers

1. **Idempotency is process-local and not bound to the operation intent or epoch.** `operationRegistry` is an in-memory map. A restart loses confirmed/unknown results, so an effect followed by a crash can be executed again under the same request ID with no durable evidence. The key is only `session ID + request ID`. It does not bind the payload or the admitted account epoch, so a reused key in a later unlock cycle or a changed title silently returns the old result. A durable journal or an explicit stale/unknown recovery record, plus an intent digest and epoch binding, is required before this can claim exactly-once retry behavior.

2. **The terminal route still has no stable idempotency key adapter.** `terminalSessionMetadata` passes `r.Context()` but does not copy `Idempotency-Key`. A missing operation ID causes a fresh random nonce for every request, so a repeated terminal metadata submission can execute a second write. The mobile route has the header adapter, while the other real route does not.

3. **Unknown local writes can leave the in-memory catalog stale.** The unknown branch deliberately skips `m.catalog[id] = record.summary()`. When `m.catalog` has already been populated, the file contains the new metadata while summaries can continue serving the previous title/pin until a reload. The result is correctly unknown, but the observed local state and the catalog are split. The recovery/observed-state rule needs to define how this durable write is reconciled without treating it as confirmed.

4. **Environment and connection generations never advance.** `batch1Generation()` initializes `batch1EnvironmentGeneration` to `1` and no changed-path code increments it. `connection_generation` is copied from that value for every operation. The adapter therefore proves account-epoch and lease invalidation, but it cannot reject an operation after an actual environment or connection replacement. Either register the real generation source or explicitly record this as an unsupported capability rather than treating all four fields as active stale boundaries.

5. **The tests are source-only evidence in this environment.** The repository's `/usr/bin/go` is not the Go toolchain (`go test` reports `Go: Unknown option: test`) and `gofmt` is unavailable. I could not compile or run `TestBatch1*`. The new tests also do not cover terminal-header idempotency, changed payload rejection, cross-unlock reuse, catalog reconciliation, or restart/crash recovery.

## Evidence and follow-up

`git diff --check` is clean for tracked files, and `git diff --no-index --check` reports no whitespace diagnostics for the two untracked Go files. No old tests were run. Before merge, add durable request/result recovery or mark retries after a crash as `unknown`, pass a stable Idempotency-Key through the terminal route, bind registry entries to the server-issued epoch and intent digest, define catalog reconciliation for an unknown local write, and provide a focused test run with a standard Go toolchain.

This review adds documentation only. It does not approve the Batch 1 diff for merge.
