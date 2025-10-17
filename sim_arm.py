import pybullet as p
import pybullet_data
import time
import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--headless', action='store_true')
args = parser.parse_args()

if args.headless:
    p.connect(p.DIRECT)
else:
    p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.loadURDF("plane.urdf")

# Cargar un robot tipo brazo (KUKA)
robot = p.loadURDF("kuka_iiwa/model.urdf", useFixedBase=True)

# Mover articulaciones en bucle
for i in range(1000):
    val = 0.5 * np.sin(2*np.pi*i/200)
    for j in range(p.getNumJoints(robot)):
        p.setJointMotorControl2(robot, j, p.POSITION_CONTROL, val)
    p.stepSimulation()
    if not args.headless:
        time.sleep(1/240)

p.disconnect()
