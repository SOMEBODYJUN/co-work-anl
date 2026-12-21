# K000079 invalid-reference diagnostics

K000079 Research was stopped before Review. The Research seat completed a substantive draft, but the new packet reference guard identified one or more `[src:...]` or `[report:ID@version]` anchors that do not resolve in the isolated validation database. The artifact, input, packet context/manifest/stdout, sidecar and startup log are preserved here.

This is a quality and engineering failure at the Research-to-Review boundary. The invalid anchors must not be hand-edited in this retry because doing so would hide whether the Research seat used the correct source IDs or report versions. No Review packet was dispatched and no database commit was attempted. The clean recovery is to fix the reference-generation/dispatch source, prepare a fresh K000079 from committed K000078, rerun independent Research with the isolated DB and verify every source/report anchor before Review.
