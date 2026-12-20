# H certificate robustness sweep

The sweep varies root separation, root direction, 64/100-agent formations, packet loss and 30 seeds. The clean control offers only the connected root.

## Aggregate mechanism checks

- Ambiguous cases: 4320.
- Cases with a globally invalid detached root: 2520.
- Baseline wrong-root acceptance among invalid-root cases: 0.500.
- H rejection recall among baseline-wrong cases: 1.000.
- H false-rejection rate in clean cases: 0.000.

## Meaning

The H layer is expected to help only when the offered alternative is locally plausible but globally invalid. Small shifts that leave the communication graph connected are not counted as failures, and clean unique-root cases measure whether H rejects a valid host step. This is evidence for conditional robustness, not a universal performance guarantee.

## Execution boundary

The sweep uses the same local host oracle as the moving benchmark. It does not claim CrazyChoir, Webots, ROS2, hardware, battery or wall-clock measurements.
