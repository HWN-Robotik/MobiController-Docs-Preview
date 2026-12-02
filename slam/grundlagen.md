---
layout: default
title: Grundlagen und Voraussetzungen
parent: SLAM & Navigation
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

## Nächster Schritt

[Koordinatensysteme und TF]({{ '/slam/tf.html' | relative_url }})
