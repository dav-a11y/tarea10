import pybullet as p
import pybullet_data
import time
import numpy as np
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--headless', action='store_true')
args = parser.parse_args()

# Modo de conexión (gráfico o sin interfaz)
if args.headless:
    p.connect(p.DIRECT)
else:
    p.connect(p.GUI)

p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.loadURDF("plane.urdf")

# Crear caja azul (carro)
collision = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.3,0.2,0.1])
visual = p.createVisualShape(p.GEOM_BOX, halfExtents=[0.3,0.2,0.1], rgbaColor=[0,0,1,1])
car = p.createMultiBody(baseMass=1, baseCollisionShapeIndex=collision, baseVisualShapeIndex=visual, basePosition=[0,0,0.2])

p.setGravity(0,0,-9.8)

for t in range(1000):
    x = 1.5 * np.sin(2*np.pi*t/200)
    p.resetBasePositionAndOrientation(car, [x,0,0.2], [0,0,0,1])
    p.stepSimulation()
    if not args.headless:
        time.sleep(1/240)

p.disconnect()
