# K000078 fenced transfer receipt diagnostics

The clean K78 Research artifact passed raw marker, literal-newline, prefix and source/report checks. Its transfer receipt, however, was written as a Markdown inline-code line beginning with a backtick rather than a parseable `claim_transfer_context:` field. The current transfer guard selected only lines whose first non-space characters were `claim_transfer_context:` and therefore returned the legacy `{files: 0}` result. This did not prove the two 06/07 paths and hashes. Review was not dispatched and no commit was attempted.

Preserve this artifact unchanged. Fix the transfer parser or formal output contract so a fenced/inline-code receipt is either parsed and verified or rejected. Then prepare a clean K78 from committed production K77.
