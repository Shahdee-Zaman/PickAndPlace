import pybullet as p
import pybullet_data
import time
import numpy as np

# Establish Connection with pybullet
p.connect(p.GUI)
p.resetSimulation()

# Setup gravity and Search path
p.setGravity(gravX = 0, gravY = 0, gravZ = -9.8)
p.setAdditionalSearchPath(path = pybullet_data.getDataPath())


# ------------------------------ Initial Setup -------------------------------------

# Setup all objects for Simulation
plane = p.loadURDF("plane.urdf")
roboArm = p.loadURDF("franka_panda/panda.urdf", useFixedBase=True)
cube = p.loadURDF("cube_small.urdf", [0.5, 0.0, 0.2])
tray = p.loadURDF("tray/traybox.urdf", [-0.5, 0.0, 0.0])

# Variable Setup
"""
roboArmNumJoints: 0-6 are the joint to move panda Arm.
roboArmFinger: 9, 10 is the index for the fingers.
roboEndEffectorIndex: The EndEffectorIndex for franka_panda/panda.urdf.
"""
roboArmNumJoints = 7
roboArmFingers = [9, 10]
roboEndEffectorIndex = 11

# Get the Cube Position and Angle
cube_position, cube_orientation = p.getBasePositionAndOrientation(cube)

# Get the Tray Position and Angle
tray_position, tray_orientation = p.getBasePositionAndOrientation(tray)

# Rest pose for the arm (safe home position)
restPoses = [0, -0.215, 0, -2.57, 0, 2.356, 2.356]


# Set initial arm position
for i in range(roboArmNumJoints):
    p.resetJointState(roboArm, i, restPoses[i])


# ------------------------------ RoboArm Controls -------------------------------------

def control_arm(target_position, target_orientation = None, force = 200, max_velocity = 0.5):
    """
    control_arm: Allows user to control arm to different position and angles.
    target_position: Robot Arm Position.
    target_orientation: Robot Arm Angle. 
    """
    if target_orientation is None:
        target_orientation = p.getQuaternionFromEuler([0, -np.pi, 0])
    jointAng = p.calculateInverseKinematics(roboArm, roboEndEffectorIndex, target_position, target_orientation) 

    for i in range(roboArmNumJoints):
        p.setJointMotorControl2(roboArm, i, p.POSITION_CONTROL,
                                jointAng[i], force = force, maxVelocity= max_velocity)   


# function to easily control the fingers as needed
def control_finger(target_position):
    """
    control_finger: Open or Close the fingers on Robot.
    target_position = 0.0: Close fingers.
    target_position = 0.4: Open fingers.
    """
    for finger in roboArmFingers:
        p.setJointMotorControl2(roboArm, finger, p.POSITION_CONTROL, targetPosition = target_position, force = 20)

def simulate(frames = 480):
    for _ in range(frames):
        p.stepSimulation()
        time.sleep(1/240)


# ------------------------------ RoboArm Movements -------------------------------------

# Open fingers and move towards the cube
control_finger(0.4)
control_arm([cube_position[0], cube_position[1], cube_position[2] - 0.2], [0, -np.pi, np.pi/4], force= 350)
simulate()

# Close fingers and move upwards with the cube
control_finger(0.0)
control_arm([cube_position[0], cube_position[1], cube_position[2] + 0.5], [0, -np.pi, np.pi/4], force= 150)
simulate()

control_arm([tray_position[0] - 0.2, tray_position[1], tray_position[2]], force= 350, max_velocity=1)
simulate(600)

control_finger(0.4)
simulate(600)