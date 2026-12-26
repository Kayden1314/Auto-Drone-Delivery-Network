# Development Environment Setup

## 1. Overview

The development environment supports autonomous drone flight, navigation, telemetry communication, and robotics software development through simulation before physical drone implementation.

## 2. Hardware Specifications

| Component | Specification |
|---|---|
| Laptop | Dell XPS 15 9520 |
| Processor | Intel Core i7-12700H |
| RAM | 16 GB DDR5 |
| GPU | NVIDIA RTX 3050 Ti |
| Ubuntu Storage | 200 GB |
| Operating System Configuration | Windows and Ubuntu dual boot |

## 3. Software Environment

| Software | Version |
|---|---|
| Ubuntu | 24.04 LTS |
| Python | 3.12.3 |
| PX4 Autopilot | v1.16.2 SITL |
| PX4 Git Commit | 54f0455ffcd755534539a7cf33a09a20bf71d29d |
| Gazebo | Harmonic (8.16.0) |
| QGroundControl | Installed |
| MAVSDK | 4.7.0 |
| ROS 2 | Jazzy Jalisco |
| IDE | Visual Studio Code |
| Version Control | Git and GitHub |

## 4. Launching the Simulation

### Terminal 1 — PX4 and Gazebo

```bash
cd ~/PX4-Autopilot
make px4_sitl gz_x500
```

### Terminal 2 — QGroundControl

```bash
cd ~/Downloads
./QGroundControl-x86_64.AppImage
```

### Terminal 3 — Python Development Environment

```bash
cd ~/Project/Auto-Drone-Delivery-Network
source ~/venvs/drone-delivery/bin/activate
```

## 5. Simulation Tests

### Connection and Telemetry Test

```bash
python test/test_connection.py
```

Verifies MAVSDK connectivity and battery telemetry.

### Autonomous Flight Test

```bash
python test/test_flight.py
```

Verifies motor arming, autonomous takeoff, hovering, and landing.

### Autonomous Navigation Test

```bash
python test/test_navigation.py
```

Verifies autonomous takeoff, Offboard control, horizontal navigation, return to the starting position, and landing.

## 6. ROS 2 Verification

ROS 2 communication was successfully verified using a C++ publisher and a Python subscriber.

Publisher:

```bash
ros2 run demo_nodes_cpp talker
```

Subscriber:

```bash
ros2 run demo_nodes_py listener
```

Network inspection:

```bash
ros2 node list
ros2 topic list
ros2 topic info /chatter
ros2 topic echo /chatter
```

## 7. Known Issues and Limitations

- IMU timestamp errors previously occurred but were not observed after restarting the simulation.
- A MAVLink heartbeat timeout occurred during an earlier navigation test.
- Communication-loss handling and landing verification require further improvement.
- Direct ROS 2 integration with PX4 has not yet been tested.
- Obstacle avoidance, multi-drone operations, delivery management, and charging operations have not yet been implemented.

## 8. Verification Results

Date: December 26, 2026

The basic development environment, autonomous flight, autonomous navigation, and ROS 2 communication tests were successfully verified.