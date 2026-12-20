# Visual application demo review

## The message the animation must make visible

The demo is a causal story about candidate-root acceptance inside one existing swarm host. It must show four distinct layers.

1. **Mission scheduler** assigns search sectors and a medical payload drop.
2. **Host controller** generates a nominal formation command and presents two locally admissible candidate roots at a corridor boundary.
3. **Acceptance layer** chooses the command. The residual-only branch sees both local residuals as acceptable. The H branch checks connectivity, work-tube and drift before publishing.
4. **Mission consequence** follows from that choice. The detached branch splits the sensing graph, leaves a search sector uncovered and misses the payload drop. The certified branch remains connected, searches the sector and delivers the payload.

The animation must keep the host and the route identical in the two panels. Only the candidate acceptance decision changes.

## Recommended story beats

- Start with a short mission card showing the same 100-agent swarm, route, two search sectors, one blocked corridor and a medical payload.
- Show the scheduler assigning the route in both panels. Label this layer `任务调度`.
- Show the host formation command in both panels. Label this layer `同一个 host 控制器`.
- At the corridor boundary, show two faint candidate paths. Both should carry `local residual ✓`.
- In the baseline panel, show `residual-only 接受 detached root`, then split the swarm into two visible components. Mark the lost relay link, the missed search sector and the failed payload drop.
- In the H panel, show `H 拒绝 detached root`, then show the connected candidate continue through the corridor. Mark `graph connected`, `D budget OK`, `sector covered` and `payload delivered`.
- End with a compact comparison card. The visual should display the measured Python model values from the report only as model values, for example `success 0.50 → 1.00` and `recovery energy 21 → 0` in the ambiguity scenario.

## Text and visual controls

- Make clear that `host_only` and `host_H` share the route, controller, initial state and fault schedule.
- State once in the footer that the animation is a Python application model. It is not a Webots, hardware or commercial-company measurement.
- Avoid naming an unnamed company as a failed system. Use `host-only / residual-only baseline` and describe the failure chain.
- Do not show an explosion, weapon, or attack target. A disaster-response inspection mission makes the operational consequence serious while remaining appropriate for a paper demo.
- Use a clear red failure path and a green certified path. Keep the same agent count and starting geometry in both panels.
- Controls should include play/pause, restart and speed. `prefers-reduced-motion` should freeze the scene at a readable mission checkpoint.

## Reviewer tests

A viewer should be able to answer these questions from the animation without reading the source.

- What does the host do?
- What is the one extra action performed by H?
- Which root is locally acceptable but globally invalid?
- What concrete mission task fails when that root is accepted?
- Why does the certified branch succeed?
- Does H change normal unique-root missions?

The demo passes this review only if the answer to the last question is visibly “no”. H should be shown accepting the same command in the open-field or unique-root portion before the corridor event.
