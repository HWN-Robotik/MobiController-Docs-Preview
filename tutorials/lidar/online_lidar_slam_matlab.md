---
layout: default
title: T17 – Online-LiDAR-SLAM mit MATLAB
parent: Tutorials
nav_order: 17
---

# T17 – Online-LiDAR-SLAM mit MATLAB

**Themenbereich:** Simulation, Kartierung und SLAM
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Einleitung

Um mittels Matlab einen online LiDAR Slam zu implementieren werden zwei ROS Nodes benötigt. Eine veröffentlicht die LiDAR Daten, die andere führt den Slam-Algorithmus aus.

## Voraussetzungen

[MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }}) und [T20 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}).

- `Matlab` Installation mit `ROS Toolbox` und `Navigation Toolbox`
- Ein `Mobi` mit `ROS2` Installation und `LiDAR`.

## LiDAR Node

Die LiDAR Node muss auf dem Mobi oder einem anderen Computer mit angeschlossenen LiDAR gestartet werden.

Den LiDAR gemäß [T8 – LiDAR einrichten]({{ '/tutorials/lidar/lidar_package.html' | relative_url }}) starten. Kein zweiter Treiber für dasselbe Gerät.

`ros2 topic echo /scan --once --qos-reliability best_effort` zur Prüfung verwenden.

**Kompatibilität** MATLAB-Version und ROS Toolbox müssen ROS2 Jazzy unterstützen. Das vorhandene Skript wurde noch nicht mit Jazzy getestet. ROS-Domain und Discovery müssen mit dem LiDAR übereinstimmen.

## MATLAB-Skript

Seitens Matlab muss das [Matlab Script]({{ '/assets/code/matlab/lidar_online.m' | relative_url }}) heruntergeladen und ausgeführt werden.
Nun erscheinen zwei Fenster. Die `Figure 1` zeigt den online Slam. Die `Waitbar` mit dem Titel `Running SLAM` erlaubt es, mit dem Drücken des `Cancel` Knopfs, das Programm zu beenden.

![Figure 1 - online SLAM]({{ '/assets/imgs/lidar/matlab_slam_figure.png' | relative_url }} "Figure 1")
![Waitbar - Running SLAM]({{ '/assets/imgs/lidar/matlab_cancel_running_slam.png' | relative_url }} "Waitbar")

## Nächster Schritt

[T18 – Autonome Navigation mit Nav2]({{ '/tutorials/nav2.html' | relative_url }})
