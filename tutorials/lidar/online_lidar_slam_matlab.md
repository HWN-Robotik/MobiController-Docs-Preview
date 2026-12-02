---
layout: default
title: T22 – Online-LiDAR-SLAM mit MATLAB
parent: Tutorials
nav_order: 22
---

# T22 – Online-LiDAR-SLAM mit MATLAB

**Themenbereich:** MATLAB und ROS2
{: .no_toc }

[PDF herunterladen]({{ '/assets/pdf/tutorials/T22.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Verarbeite laufende LiDAR-Messungen mit MATLAB zu einer SLAM-Karte.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Scan-Topic prüfen.
- Live-Daten verarbeiten.
- Kartenaufbau beobachten.

## Einleitung

Um mittels Matlab einen online LiDAR Slam zu implementieren werden zwei ROS Nodes benötigt. Eine veröffentlicht die LiDAR Daten, die andere führt den Slam-Algorithmus aus.

## Voraussetzungen

[MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }}) und [T18 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}).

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

## Erwartetes Ergebnis

Bei kompatiblem Skript aktualisiert sich die Karte und die Verarbeitung lässt sich beenden.

## Nächster Schritt

[Tutorials]({{ '/tutorials/tutorials.html' | relative_url }})
