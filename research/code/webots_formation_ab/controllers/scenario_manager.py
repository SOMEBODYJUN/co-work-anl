from controller import Supervisor
import csv
import json
from pathlib import Path

sim = Supervisor()
step_ms = int(sim.getBasicTimeStep())
node_names = ["A0", "A1", "A2", "A3"]
fields = []
for name in node_names:
    node = sim.getFromDef(name)
    fields.append(node.getField("translation") if node else None)

rows = []

def components(points, radius=2.2):
    parent = list(range(len(points)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def union(i, j):
        i, j = find(i), find(j)
        if i != j:
            parent[j] = i
    for i in range(len(points)):
        for j in range(i):
            dx = points[i][0] - points[j][0]
            dz = points[i][2] - points[j][2]
            if (dx * dx + dz * dz) ** 0.5 <= radius:
                union(i, j)
    return len({find(i) for i in range(len(points))})

while sim.step(step_ms) != -1:
    points = []
    for field in fields:
        if field is None:
            points.append((0.0, 0.0, 0.0))
        else:
            value = field.getSFVec3f()
            points.append(tuple(value))
    rows.append({
        "time": sim.getTime(),
        "components": components(points),
        "x_mean": sum(p[0] for p in points) / len(points),
        "z_mean": sum(p[2] for p in points) / len(points),
        "max_pair_distance": max(
            ((points[i][0] - points[j][0]) ** 2 + (points[i][2] - points[j][2]) ** 2) ** 0.5
            for i in range(len(points)) for j in range(i)
        ),
    })
    if sim.getTime() > 45.0:
        break

out = Path("product_run_metrics.csv")
with out.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=rows[0].keys() if rows else ["time"])
    writer.writeheader()
    writer.writerows(rows)
Path("product_run_summary.json").write_text(json.dumps({
    "samples": len(rows),
    "final_components": rows[-1]["components"] if rows else None,
    "max_pair_distance": max((r["max_pair_distance"] for r in rows), default=None),
}, indent=2))
print(json.dumps({"samples": len(rows), "output": str(out.resolve())}))
