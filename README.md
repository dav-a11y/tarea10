# Dockerización de Simulaciones en PyBullet

Este proyecto contiene la **dockerización de tres simulaciones** desarrolladas en **PyBullet**:

1. Carro móvil  

sudo docker run -it --rm \
  --env="DISPLAY=$DISPLAY" \
  --env="QT_X11_NO_MITSHM=1" \
  --device /dev/dri \
  --group-add video \
  --network=host \
  --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
  pybullet-sim sim_car.py


2. Brazo robótico  

sudo docker run -it --rm \
  --env="DISPLAY=$DISPLAY" \
  --env="QT_X11_NO_MITSHM=1" \
  --device /dev/dri \
  --group-add video \
  --network=host \
  --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
  pybullet-sim sim_arm.py


3. Robot tipo Viper  

sudo docker run -it --rm \
  --env="DISPLAY=$DISPLAY" \
  --env="QT_X11_NO_MITSHM=1" \
  --device /dev/dri \
  --group-add video \
  --network=host \
  --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
  pybullet-sim sim_viper.py


El objetivo es ejecutar las simulaciones en **contenedores Docker** con soporte gráfico (X11), garantizando **portabilidad**, **reproducibilidad** y **aislamiento** del entorno.

---

## Comando utiles
para iiciar interfaz:
xhost +local:root

## overleaf 
para ver mas informacion remitase a:

[Ver informe en Overleaf](https://es.overleaf.com/read/mjmzpfnfdjnh#ac58be)

 


