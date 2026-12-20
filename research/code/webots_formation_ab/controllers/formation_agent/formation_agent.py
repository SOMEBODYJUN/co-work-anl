"""Moving formation controller for the product-level Webots scenario.

The controller is intentionally modular. A nominal formation command is built
from leader/follower and obstacle terms. The H-style acceptance layer checks the
predicted sensing graph, work-tube margin and cumulative drift before sending
wheel commands. It is a host-controller integration test, not a replacement for
MPC/CBF.
"""
from controller import Robot
import json
import math

robot = Robot()
step_ms = int(robot.getBasicTimeStep())
dt = step_ms / 1000.0
custom_data = robot.getCustomData() or "0|h_validator"
parts = custom_data.split("|", 1)
agent_id = int(parts[0])
mode = parts[1] if len(parts) == 2 else "h_validator"
left = robot.getDevice("left wheel motor")
right = robot.getDevice("right wheel motor")
for motor in (left, right):
    motor.setPosition(float("inf"))
    motor.setVelocity(0.0)
gps = robot.getDevice("gps")
gps.enable(step_ms)
imu = robot.getDevice("imu")
imu.enable(step_ms)
radio = robot.getDevice("radio")
rx = robot.getDevice("radio_rx")
rx.enable(step_ms)
front = robot.getDevice("front_ds")
front.enable(step_ms)

WHEEL_RADIUS = 0.06
WHEEL_BASE = 0.36
SENSE_RADIUS = 2.2
WORK_RADIUS = 6.0
MAX_SPEED = 0.75
MAX_OMEGA = 1.8
slots = [(0.0, 0.0), (0.0, -0.7), (0.0, 0.7), (-0.7, 0.0)]
waypoints = [(-4.0, -2.0), (-1.0, -2.0), (-1.0, 2.0), (3.0, 2.0), (4.0, 0.0)]
waypoint_index = 0
neighbors = {}
start = None
cumulative_drift = 0.0
rejects = 0
accepted = 0


def norm(x, z):
    return math.sqrt(x * x + z * z)


def clamp(value, lo, hi):
    return max(lo, min(hi, value))


def position():
    values = gps.getValues()
    return float(values[0]), float(values[2])


def yaw():
    return float(imu.getRollPitchYaw()[2])


def broadcast(qx, qz):
    packet = json.dumps({"id": agent_id, "x": qx, "z": qz}).encode("utf-8")
    radio.send(packet)


def receive():
    while rx.getQueueLength():
        try:
            message = json.loads(rx.getData().decode("utf-8"))
            neighbors[int(message["id"])] = (float(message["x"]), float(message["z"]))
        finally:
            rx.nextPacket()


def target_for(qx, qz):
    global waypoint_index
    if agent_id == 0:
        target = waypoints[waypoint_index]
        if norm(target[0] - qx, target[1] - qz) < 0.35 and waypoint_index < len(waypoints) - 1:
            waypoint_index += 1
        return waypoints[waypoint_index]
    leader = neighbors.get(0, (qx, qz))
    dx, dz = slots[agent_id]
    return leader[0] + dx, leader[1] + dz


def nominal_velocity(qx, qz):
    tx, tz = target_for(qx, qz)
    ex, ez = tx - qx, tz - qz
    scale = min(1.0, MAX_SPEED / max(norm(ex, ez), 1e-9))
    vx, vz = ex * scale, ez * scale
    # A local obstacle term. The host controller keeps the rest of the stack.
    obstacle = float(front.getValue())
    if obstacle > 700.0:
        vx, vz = -vz, vx
    return vx, vz


def graph_connected(predicted):
    seen = {0}
    changed = True
    while changed:
        changed = False
        for i in range(4):
            if i in seen:
                continue
            for j in seen:
                if norm(predicted[i][0] - predicted[j][0], predicted[i][1] - predicted[j][1]) <= SENSE_RADIUS:
                    seen.add(i)
                    changed = True
                    break
    return len(seen) == 4


def h_accept(qx, qz, vx, vz):
    global cumulative_drift, rejects
    proposed = (qx + vx * dt, qz + vz * dt)
    predicted = {agent_id: proposed}
    for i in range(4):
        if i == agent_id:
            continue
        predicted[i] = neighbors.get(i, (qx, qz))
    if start is None or norm(proposed[0] - start[0], proposed[1] - start[1]) > WORK_RADIUS:
        rejects += 1
        return 0.0, 0.0, False
    if not graph_connected(predicted):
        rejects += 1
        return 0.25 * vx, 0.25 * vz, False
    if cumulative_drift + norm(vx, vz) * dt > WORK_RADIUS:
        rejects += 1
        return 0.0, 0.0, False
    cumulative_drift += norm(vx, vz) * dt
    return vx, vz, True


while robot.step(step_ms) != -1:
    qx, qz = position()
    if start is None:
        start = (qx, qz)
    broadcast(qx, qz)
    receive()
    vx, vz = nominal_velocity(qx, qz)
    if mode == "h_validator":
        vx, vz, ok = h_accept(qx, qz, vx, vz)
        accepted += int(ok)
    else:
        ok = True
        accepted += 1
    heading = yaw()
    body_v = math.cos(heading) * vx + math.sin(heading) * vz
    body_w = -math.sin(heading) * vx + math.cos(heading) * vz
    left_speed = clamp((body_v - body_w * WHEEL_BASE / 2) / WHEEL_RADIUS, -12.0, 12.0)
    right_speed = clamp((body_v + body_w * WHEEL_BASE / 2) / WHEEL_RADIUS, -12.0, 12.0)
    left.setVelocity(left_speed)
    right.setVelocity(right_speed)
    if robot.getTime() % 2.0 < dt:
        print(json.dumps({"agent": agent_id, "connected_accepts": accepted,
                          "mode": mode, "H_rejects": rejects, "drift_budget": cumulative_drift,
                          "neighbors": len(neighbors)}))
