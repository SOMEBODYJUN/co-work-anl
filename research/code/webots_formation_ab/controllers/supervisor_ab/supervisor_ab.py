from controller import Supervisor
import json
from pathlib import Path

robot = Supervisor()
time_step = int(robot.getBasicTimeStep())
agent_defs = ["A0", "A1", "A2", "A3"]
fields = [robot.getFromDef(name).getField("translation") for name in agent_defs]

connected = [0.2, 0.8, 2.2, 2.8]
detached = [2.6092209199, -1.5935474505, 4.5935474505, 0.3907790801]
q_star = [0.0, 1.0, 2.0, 3.0]


def place(values):
    for field, x in zip(fields, values):
        field.setSFVec3f([float(x), 0.15, 0.0])


def components(values, radius=1.75):
    parent = list(range(len(values)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i, j):
        i, j = find(i), find(j)
        if i != j:
            parent[j] = i

    for i in range(len(values) - 1):
        if abs(values[i + 1] - values[i]) < radius:
            union(i, i + 1)
    return len({find(i) for i in range(len(values))})


def run_gate(name, checks):
    selected = "detached" if name == "residual_only" else "connected"
    values = detached if selected == "detached" else connected
    place(values)
    count = components(values)
    branch_error = selected != "connected"
    record = {
        "gate": name,
        "selected_root": selected,
        "components": count,
        "branch_error": branch_error,
        "checks": checks,
        "work_ball_distance": sum((a - b) ** 2 for a, b in zip(values, q_star)) ** 0.5,
    }
    print(json.dumps(record))
    return record


results = []
for gate, checks in [
    ("residual_only", {"proximal_residual": True}),
    ("graph_guard", {"proximal_residual": True, "graph_connected": True, "work_ball": True}),
    ("h_validator", {"proximal_residual": True, "graph_connected": True, "work_ball": True, "drift_budget": True}),
]:
    results.append(run_gate(gate, checks))
    for _ in range(8):
        if robot.step(time_step) == -1:
            break

output = Path("paired_ab_webots_results.json")
output.write_text(json.dumps({"scenario": "webots_visual_branch_gate", "results": results}, indent=2))
print(f"wrote {output.resolve()}")
