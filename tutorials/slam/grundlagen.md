---
layout: default
title: Grundlagen und Voraussetzungen
parent: SLAM
grand_parent: Tutorials
nav_order: 1
---

# Grundlagen und Voraussetzungen

SLAM Toolbox verarbeitet Laserscans und die zeitlich passenden Robotertransformationen. Durch den Vergleich aufeinanderfolgender Scans und das Wiedererkennen bereits besuchter Orte können Positionsfehler reduziert werden.

## Daten und Koordinatensysteme

| Element | Funktion |
| --- | --- |
| `/scan` | LiDAR-Messungen (`sensor_msgs/msg/LaserScan`) |
| `/odom` | Odometrie (`nav_msgs/msg/Odometry`) |
| `/tf`, `/tf_static` | Transformationen zwischen Koordinatensystemen |
| `/map` | Belegungskarte (`nav_msgs/msg/OccupancyGrid`) |

```text
map -> odom -> base_link -> laser_frame
```

SLAM Toolbox erzeugt `map → odom`. Die Roboteranbindung muss `odom → base_link` und `base_link → laser_frame` bereitstellen. Das Topic `/odom` allein ersetzt keine TF-Transformation.

## Installation

[SLAM Toolbox installieren]({{ '/ros2/slam_toolbox.html' | relative_url }}) und [Nav2 installieren]({{ '/ros2/nav2.html' | relative_url }}) (für Kartenspeicherung).

## TF und Koordinatentransformationen

TF (`tf2`) verwaltet Position und Orientierung von Koordinatensystemen relativ zueinander.

| Koordinatensystem | Bedeutung |
| --- | --- |
| `map` | Globales Kartenkoordinatensystem |
| `odom` | Lokales, kontinuierliches Odometrie-Koordinatensystem |
| `base_link` | Roboterkoordinatensystem |
| `laser_frame` | LiDAR-Koordinatensystem (Beispielname) |

```text
map
  |  SLAM Toolbox (Kartenkorrektur)
  v
odom
  |  Odometrie (Roboterbewegung)
  v
base_link
  |  Robotermodell / URDF (Sensormontage)
  v
laser_frame
```

- `/tf` überträgt dynamische Transformationen, etwa die Roboterbewegung.
- `/tf_static` überträgt feste Transformationen, etwa die Montageposition des LiDAR.

SLAM Toolbox benötigt die Sensorposition zum Zeitpunkt jeder Lasermessung. Ein `/odom`-Topic allein stellt diese Transformation nicht bereit.

## TF-Bridge in Gazebo

Gazebo und ROS2 verwenden unterschiedliche Kommunikationssysteme. `ros_gz_bridge` kann die von Gazebo erzeugten Transformationen nach ROS2 übertragen.

```text
Gazebo -> ros_gz_bridge -> ROS2 /tf
                           odom -> base_link
```

Die Bridge erzeugt keine fehlende Odometrie. Gazebo muss die passende Transformation liefern; alternativ kann eine ROS2-Node sie aus der Odometrie veröffentlichen. Jede Transformation darf nur eine zuständige Quelle haben.

| Virtueller Mobi | Realer Mobi |
| --- | --- |
| Simulierte Odometrie | Odometrie aus Encoderwerten, ggf. IMU |
| Gazebo-Bridge oder ROS2-Node | ROS2-Odometrie-Node |
| Simulierter LiDAR | Realer LiDAR |

Beim realen Mobi ist keine Gazebo-Bridge erforderlich. Entscheidend ist in beiden Fällen ein vollständiger TF-Baum.

## TF prüfen

Nach der Installation und dem Start der Simulation auf dem Ubuntu-PC:

```bash
ros2 run tf2_ros tf2_echo odom base_link
ros2 run tf2_tools view_frames
```

Den ersten Befehl mit `Ctrl+C` beenden, bevor der zweite ausgeführt wird.

**Erwartet** `tf2_echo` zeigt Position und Orientierung an. `view_frames` erzeugt eine PDF-Datei des TF-Baums.

Den tatsächlichen LiDAR-Frame ermitteln:

```bash
ros2 topic echo /scan --once --field header.frame_id
```

Die Transformation von `base_link` zum ausgegebenen Sensor-Frame ebenfalls mit `tf2_echo` prüfen. Bei abweichenden Frame-Namen die Befehle anpassen. `map → odom` wird erst nach dem Start von SLAM Toolbox erwartet. In der Simulation müssen die beteiligten Nodes dieselbe Simulationszeit verwenden.

## Nächster Schritt

[SLAM mit virtuellem Mobi]({{ '/tutorials/slam/virtuell.html' | relative_url }})

