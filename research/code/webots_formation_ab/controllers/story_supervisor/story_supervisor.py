from controller import Supervisor
import json
from pathlib import Path

sim = Supervisor()
step = int(sim.getBasicTimeStep())
centers = {"R": -4.0, "G": 0.0, "H": 4.0}
fields = {name: [sim.getFromDef(f"{name}{i}").getField("translation") for i in range(4)] for name in centers}
initial = [-0.6, -0.2, 0.2, 0.6]
connected = [-0.9, -0.3, 0.3, 0.9]
detached = [-1.6, -0.5, 0.6, 1.7]
TOTAL_FRAMES = 120
AMBIGUITY_START = 42
AMBIGUITY_END = 72
RECOVERY_END = 96

def place(panel, local_x, z):
    for field, x in zip(fields[panel], local_x):
        field.setSFVec3f([centers[panel] + float(x), 0.2, float(z)])

def interp(a, b, u):
    return [x + (y - x) * u for x, y in zip(a, b)]

def root_layout(panel, frame):
    route_u = min(frame / float(TOTAL_FRAMES), 1.0)
    route_z = 0.75 - 1.5 * route_u
    connected_now = interp(initial, connected, min(frame / 36.0, 1.0))
    if panel == "R" and AMBIGUITY_START <= frame < AMBIGUITY_END:
        event_u = (frame - AMBIGUITY_START) / float(AMBIGUITY_END - AMBIGUITY_START)
        return interp(connected_now, detached, min(event_u * 1.5, 1.0)), route_z, "detached"
    if panel == "R" and frame >= AMBIGUITY_END:
        recover_u = min((frame - AMBIGUITY_END) / float(RECOVERY_END - AMBIGUITY_END), 1.0)
        return interp(detached, connected_now, recover_u), route_z, "recovery"
    return connected_now, route_z, "connected"

records = []
replans = 0
energy = {"R": 0.0, "G": 0.0, "H": 0.0}
for frame in range(TOTAL_FRAMES + 1):
    states = {}
    for panel in ("R", "G", "H"):
        layout, z, state = root_layout(panel, frame)
        place(panel, layout, z)
        states[panel] = state
        energy[panel] += 1.0
    if frame == AMBIGUITY_START:
        replans += 1
        energy["R"] += 14.0
        print(json.dumps({"event": "root_ambiguity", "frame": frame,
                          "residual_only": "detached_root_executed",
                          "graph_guard": "connected_root", "h_validator": "connected_root"}))
    if frame % 20 == 0 or frame == TOTAL_FRAMES:
        print(json.dumps({"frame": frame, "states": states, "energy": energy, "replans": replans}))
    if sim.step(step) == -1:
        break
results = {"story": "animated task-level root selection", "frames": TOTAL_FRAMES,
           "ambiguity_window": [AMBIGUITY_START, AMBIGUITY_END],
           "replans": {"residual_only": replans, "graph_guard": 0, "h_validator": 0},
           "energy_proxy": energy,
           "branch_error": {"residual_only": True, "graph_guard": False, "h_validator": False},
           "theory": {"H0": 3.7651340314508843, "Q": 468.2314977847858,
                      "m": 3.2233181876667456, "D": 0.0,
                      "pose_identity_error": 1.4210854715202004e-14}}
Path("formation_story_results.json").write_text(json.dumps(results, indent=2))
print(f"wrote {Path('formation_story_results.json').resolve()}")
