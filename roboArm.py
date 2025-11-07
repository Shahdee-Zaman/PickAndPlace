import pybullet as p
import pybullet_data
import time

p.connect(p.GUI)
p.resetSimulation()

# setup gravity and search path
p.setGravity(gravX = 0, gravY = 0, gravZ = -9.8)
p.setAdditionalSearchPath(path = pybullet_data.getDataPath())

# Setup plane
plane = p.loadURDF("plane.urdf")

# Load robotic arm
roboArm = p.loadURDF("franka_panda/panda.urdf", useFixedBase=True)

# Arm joints are 0-6
roboArmNumJoints = 7
# Arm fingers are 9-10
roboArmFingers = [9, 10]



# function to easily control the fingers as needed
def control_finger(target_position):
    for finger in roboArmFingers:
        p.setJointMotorControl2(roboArm, finger, p.POSITION_CONTROL, target_position = target_position, force = 20)

# Rest pose for the arm (safe home position)
restPoses = [0, -0.215, 0, -2.57, 0, 2.356, 2.356]

# Set initial arm position
for i in range(roboArmNumJoints):
    p.resetJointState(roboArm, i, restPoses[i])
    p.stepSimulation()