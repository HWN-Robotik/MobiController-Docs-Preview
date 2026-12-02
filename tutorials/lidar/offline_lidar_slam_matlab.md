---
layout: default
title: T21 – Offline-LiDAR-SLAM mit MATLAB
parent: Tutorials
nav_order: 21
---

# T21 – Offline-LiDAR-SLAM mit MATLAB

**Themenbereich:** MATLAB und ROS2
{: .no_toc }

[PDF herunterladen]({{ '/assets/pdf/tutorials/T21.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Erzeuge aus aufgezeichneten LiDAR-Daten eine Karte und einen Roboterpfad in MATLAB.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- ROS-Bag einlesen.
- Skriptparameter variieren.
- Karte interpretieren.

## Voraussetzungen

[MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }}) und [T18 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}).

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

## Erwartetes Ergebnis

Bei kompatiblem Skript erscheinen Scanüberlagerung, Pfad und Belegungskarte.

## Nächster Schritt

[T22 – Online-LiDAR-SLAM mit MATLAB]({{ '/tutorials/lidar/online_lidar_slam_matlab.html' | relative_url }})
