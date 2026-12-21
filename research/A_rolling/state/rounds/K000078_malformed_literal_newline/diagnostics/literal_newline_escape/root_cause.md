# K000078 literal newline escape diagnostics

Production K78 Research was stopped before Review and commit. The raw `research.md` contains 92 literal backslash-n (`\\n`) sequences and only 11 actual newline bytes. For example, the first substantive section is stored as one line containing `\\n## 原文完整读取与处置\\n\\n...`, so the staged Research artifact is malformed even though the semantic text is present. The startup checkpoint and marker protocol were not hand-edited. Review was not dispatched and no production database mutation occurred for K78.

Root cause is a Research write that serialized escaped newline text into the Markdown artifact. The source dispatch must reject literal newline escapes before Review and the formal K78 run must be regenerated from committed production K77. Do not manually repair this artifact.
