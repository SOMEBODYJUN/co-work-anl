# K83 transfer context parser mismatch

The Research artifact used `claim_transfer_context：[...]` with a full-width colon. The packet parser looked only for the ASCII `claim_transfer_context:` token, returned `files=0` with a legacy-artifact label, and therefore did not establish a positive transfer guard. The round was stopped before Review and commit, preserved unchanged, and will be retried after the parser rejects or correctly parses the delimiter.
