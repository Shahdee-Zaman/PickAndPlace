# PickAndPlace – Franka Panda Object Manipulation

A PyBullet simulation project demonstrating robotic pick-and-place operations using the Franka Panda robotic arm.

<video width="720" controls>
  <source src="https://raw.githubusercontent.com/Shahdee-Zaman/PickAndPlace/main/roboarm_demo.mp4" type="video/mp4">
  Video playback not supported. See `roboarm_demo.mp4` in the repository.
</video>

## Features

- **Franka Panda 7-DOF robotic arm** simulation
- **Inverse kinematics** for end-effector positioning
- **Gripper control** for object manipulation
- **Smooth motion** with velocity-limited trajectories
- **Physics simulation** with PyBullet

## Requirements
```
pybullet
numpy
```

## Installation
```bash
pip install pybullet numpy
```

## Usage

Run the main script:
```bash
python roboArm.py
```

The simulation will:
1. Initialize the robot and environment
2. Move the gripper above the cube
3. Descend and grasp the cube
4. Lift and transport to the tray
5. Release the cube into the tray

## Project Structure
```
roboArm.py          # Main simulation script
roboarm_demo.mp4    # Video demo of the simulation
```

## Environment Setup

The simulation environment includes:
- **Plane**: Ground surface for objects (`plane.urdf`)
- **Cube**: Small cube object to manipulate (`cube_small.urdf`)
- **Tray**: Target container for placement (`tray/traybox.urdf`)
- **Gravity**: Standard Earth gravity (-9.8 m/s²)

Objects are loaded from PyBullet's built-in URDF library.

## Key Components

### Robot Configuration
- **Arm joints**: 0-6 (7 DOF)
- **Gripper fingers**: Joints 9-10
- **End effector**: Link 11

### Functions

#### `control_arm(target_position, target_orientation=None, force=200, max_velocity=0.5)`
Moves the robot arm's end effector to a target position using inverse kinematics.
- `target_position`: [x, y, z] coordinates
- `target_orientation`: Quaternion or None (defaults to downward grip)
- `force`: Maximum force applied by joints (N)
- `max_velocity`: Maximum joint velocity (rad/s)

#### `control_finger(target_position)`
Controls the gripper fingers for opening/closing.
- `target_position`: 0.0 (closed) to 0.04 (open)

#### `simulate(frames=480)`
Steps the physics simulation for smooth motion visualization.
- `frames`: Number of simulation steps (default: 2 seconds at 240 Hz)

## Parameters

## Future Enhancements

- [ ] Multiple object manipulation
- [ ] Different object shapes (spheres, cylinders)
- [ ] Sorting by color/type

## License

MIT

## Acknowledgments

- Franka Panda URDF from PyBullet data
- PyBullet physics simulation framework
