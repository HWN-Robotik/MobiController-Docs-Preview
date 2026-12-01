---
layout: default
title: Sensoren und ROS2-Topics
parent: Mobi – virtuell
nav_order: 3
---

# Sensoren und ROS2-Topics

## Ultraschallsensoren

| Sensor | Richtung | ROS2-Topic |
| --- | --- | --- |
| Vorne links | +X | `/ultrasonic/front_left` |
| Vorne rechts | +X | `/ultrasonic/front_right` |
| Hinten links | −X | `/ultrasonic/rear_left` |
| Hinten rechts | −X | `/ultrasonic/rear_right` |
| Links | +Y | `/ultrasonic/left` |
| Rechts | −Y | `/ultrasonic/right` |

Die Sensoren haben eigene `us_*_range_frame`-Koordinatensysteme.

| Eigenschaft | Wert |
| --- | --- |
| Öffnungswinkel | 30° |
| Messbereich | 0,02–4,0 m |
| Aktualisierungsrate | 10 Hz |
| Gazebo-Strahlen pro Sensor | 9 |
| ROS2-Nachricht | `sensor_msgs/msg/Range` |

## Messwerte prüfen

Nach dem Start von Gazebo und Ultraschall-Konverter

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic list
ros2 topic echo /ultrasonic/left --once
```

**Erwartet** Eine Range-Nachricht mit Entfernungsangabe in Metern. `inf` kann bedeuten, dass kein Hindernis innerhalb des Messbereichs erkannt wird.

## Weitere ROS2-Topics

`/cmd_vel`, `/odom`, `/scan`, `/imu`, `/joint_states`, `/robot_description`, `/tf` und `/tf_static`.

Einzelne Topics können mit `ros2 topic info <topic>` überprüft werden.

## Nächster Schritt

[Simulationsmodell und Grenzen]({{ '/mobi_virtuell/modell.html' | relative_url }})
