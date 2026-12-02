---
layout: default
title: T16 – Offline-LiDAR-SLAM mit MATLAB
parent: Tutorials
nav_order: 16
---

# T16 – Offline-LiDAR-SLAM mit MATLAB

**Themenbereich:** Simulation, Kartierung und SLAM
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Voraussetzungen

[MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }}) und [T20 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}).

- `Matlab` Installation mit `ROS Toolbox` und `Navigation Toolbox`

**Kompatibilität** Das historische ROS-Bag und Skript müssen mit der eingesetzten MATLAB-Version und ROS Toolbox geprüft werden.

## Umsetzung

Um mittels Matlab einen offline LiDAR Slam zu implementieren, wird ein ROS-Bag eines LiDAR Scans benötigt.
Ein Beispiel ROS-Bag kann [hier](https://github.com/HWN-Robotik/MobiController-Docs-Preview/tree/main/assets/ros/rosbag2){:target="_blank" rel="noopener noreferrer"} heruntergeladen werden.

Anschließend kann das [Matlab Script]({{ '/assets/code/matlab/lidar_offline.m' | relative_url }}) heruntergeladen werden.
Dieses sollte im gleichen Ordner liegen, wie das ROS-Bag. Alternativ kann auch der Dateipfad im Script angepasst werden.
Ohne Anpassung des Dateipfades sollte die Ordnerstruktur wie folgt aussehen:

```
.
├── lidar_offline.m
└── rosbag2
    ├── metadata.yaml
    └── rosbag2_2023_10_17-11_01_52_0.db3
```

Bevor das Script ausgeführt wird, kann dieses noch Konfiguriert werden.
Es ist empfehlenswert die Werte `gap`, `trim_start` und `trim_end` an das eigene ROS-Bag anzupassen.

Nachdem alle Anpassungen wie gewünscht erfolgt sind, kann das Script ausgeführt werden. Nun erscheint zuerst ein Ladebalken, anschließend öffnen sich zwei Plots.
`Figure 1` zeigt die überlagerten LiDAR Scans und den daraus berechneten Pfad.
`Figure 2` stellt die erstellte Occupancy Map und den zurückgelegten Pfad dar.

![Figure 1 - Pointcloud]({{ '/assets/imgs/lidar/matlab_slam_offline_pointcloud.png' | relative_url }} "Figure 1")
![Figure 2 - Occupancy Map]({{ '/assets/imgs/lidar/matlab_slam_offline_occ_map.png' | relative_url }} "Figure 2")

## Nächster Schritt

[T17 – Online-LiDAR-SLAM mit MATLAB]({{ '/tutorials/lidar/online_lidar_slam_matlab.html' | relative_url }})
