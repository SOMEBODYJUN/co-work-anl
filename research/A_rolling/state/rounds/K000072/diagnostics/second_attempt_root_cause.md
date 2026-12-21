# K000072 Research second-seat startup diagnostics

The fresh retry seat was dispatched after the first seat's 3,244-byte partial was archived and Main restored the 228-byte bootstrap. The retry remained at that bootstrap with marker counts 1/0 for approximately 150 seconds and was interrupted before any staged append. No Review, decision, database commit, or Git operation occurred. The second bootstrap and packet evidence are preserved here.

This is a second seat-startup no-progress event. A third fresh dispatch must be monitored from the first write and must not reuse either archived artifact.
