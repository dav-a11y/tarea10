import pybullet as p
import pybullet_data
import time
import math
import random

# Iniciar simulación
physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, 0)  # Sin gravedad para volar

# Cargar el plano y el modelo
planeId = p.loadURDF("plane.urdf")
start_pos = [0, 0, 1]  # inicia 1 metro sobre el suelo
start_orientation = p.getQuaternionFromEuler([0, 0, 0])

# Cargar una caja simulando un dron (puedes cambiar por tu URDF si lo tienes)
viper = p.loadURDF("r2d2.urdf", start_pos, start_orientation)

# Parámetros de movimiento
amplitud = 0.5
velocidad = 1.0

# Bucle principal
t = 0
while True:
    # Movimiento sinusoidal en el aire
    x = math.sin(t) * 2
    y = math.cos(t) * 2
    z = 1.5 + math.sin(t * 2) * amplitud  # Oscila arriba y abajo
    
    p.resetBasePositionAndOrientation(viper, [x, y, z], p.getQuaternionFromEuler([0, 0, t]))
    
    p.stepSimulation()
    t += 0.02
    time.sleep(1./240.)
