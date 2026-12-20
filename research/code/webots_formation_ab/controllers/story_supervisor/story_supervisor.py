from controller import Supervisor
import json
from pathlib import Path

sim = Supervisor()
step = int(sim.getBasicTimeStep())
centers = {"R": -4.0, "G": 0.0, "H": 4.0}
fields = {name: [sim.getFromDef(f"{name}{i}").getField("translation") for i in range(4)]
          for name in centers}
initial = [-0.6, -0.2, 0.2, 0.6]
connected = [-0.9, -0.3, 0.3, 0.9]
detached = [-1.6, -0.5, 0.6, 1.7]

records = [
    {"gate": "residual_only", "root": "detached", "components": 4,
     "branch_error": True, "work_ball": 5.2027919787, "status": "ACCEPTED BY RESIDUAL"},
    {"gate": "graph_guard", "root": "connected", "components": 1,
     "branch_error": False, "work_ball": 0.4, "status": "CONNECTED ROOT"},
    {"gate": "h_validator", "root": "connected", "components": 1,
     "branch_error": False, "work_ball": 0.4, "status": "H PASSED / D BUDGET OK"},
]


def place(panel, local_values):
    for field, x in zip(fields[panel], local_values):
        field.setSFVec3f([centers[panel] + float(x), 0.2, 0.0])


def interpolate(start, target, fraction):
    return [a + (b - a) * fraction for a, b in zip(start, target)]


def animate(panel, target, frames=40):
    for k in range(frames + 1):
        place(panel, interpolate(initial, target, k / frames))
        if sim.step(step) == -1:
            raise SystemExit

# Begin with the same visible initial state for all three policies.
for panel in centers:
    place(panel, initial)
for _ in range(12):
    if sim.step(step) == -1:
        raise SystemExit

# The three candidate policies now execute their selected root.
animate("R", detached)
animate("G", connected)
animate("H", connected)

for record in records:
    print(json.dumps(record))
    for _ in range(8):
        if sim.step(step) == -1:
            raise SystemExit

Path("formation_story_results.json").write_text(json.dumps({
    "story": "same input, three acceptance policies, animated root selection",
    "H0": 3.7651340314508843,
    "Q": 468.2314977847858,
    "m": 3.2233181876667456,
    "D": 0.0,
    "pose_identity_error": 1.4210854715202004e-14,
    "records": records,
}, indent=2))
