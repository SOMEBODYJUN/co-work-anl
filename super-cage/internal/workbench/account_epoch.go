package workbench

import "context"

// accountEpochKey carries the unlock epoch admitted by the HTTP handler.
// Operations must not gain authority from a later unlock while waiting.
type accountEpochKey struct{}

// validateAccountMutation rejects work admitted under an unlock epoch that has
// since been cancelled. Mutations that touch guest credentials must call this
// again after waiting for the operation lock and immediately before persisting
// the local roster.
func (s *Server) validateAccountMutation(ctx context.Context) error {
	if ctx == nil || s.account == nil {
		return errClaudeAccessLost
	}
	epoch, unlocked := s.account.access()
	requested, _ := ctx.Value(accountEpochKey{}).(context.Context)
	if !unlocked || ctx.Err() != nil || requested != nil && requested != epoch {
		return errClaudeAccessLost
	}
	return nil
}
