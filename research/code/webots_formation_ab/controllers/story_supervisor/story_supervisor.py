from controller import Supervisor
import json
from pathlib import Path

sim = Supervisor()
step = int(sim.getBasicTimeStep())
records = [
    {"gate": "residual_only", "root": "detached", "components": 4,
     "branch_error": True, "work_ball": 5.2027919787, "status": "ACCEPTED BY RESIDUAL"},
    {"gate": "graph_guard", "root": "connected", "components": 1,
     "branch_error": False, "work_ball": 0.4, "status": "CONNECTED ROOT"},
    {"gate": "h_validator", "root": "connected", "components": 1,
     "branch_error": False, "work_ball": 0.4, "status": "H PASSED / D BUDGET OK"},
]
for record in records:
    print(json.dumps(record))
    for _ in range(10):
        if sim.step(step) == -1:
            raise SystemExit
Path("formation_story_results.json").write_text(json.dumps({
    "story": "same input, three acceptance policies",
    "H0": 3.7651340314508843,
    "Q": 468.2314977847858,
    "m": 3.2233181876667456,
    "D": 0.0,
    "pose_identity_error": 1.4210854715202004e-14,
    "records": records,
}, indent=2))
