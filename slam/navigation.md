---
layout: default
title: Lokalisierung und Navigation
parent: SLAM & Navigation
nav_order: 6
---

# Lokalisierung und Navigation

## Lokalisierung

Eine gespeicherte Karte dient als Referenz für die Positionsbestimmung. Nav2 verwendet beispielsweise AMCL mit einer Belegungskarte. SLAM Toolbox bietet alternativ einen Lokalisierungsmodus auf Basis eines zuvor gespeicherten Pose-Graphen.

## Autonome Navigation

Voraussetzung ist die abgeschlossene [Nav2-Installation]({{ '/ros2/nav2.html' | relative_url }}).

Nav2 ergänzt Pfadplanung, Hindernisvermeidung und Fahrregelung. Voraussetzungen sind eine konsistente TF-Kette, Odometrie, Sensordaten, Roboterabmessungen und eine geprüfte Schnittstelle für Fahrbefehle.

**Noch zu prüfen** Eine Mobi-spezifische Nav2-Konfiguration ist nicht Bestandteil der vorliegenden Simulation. Die Konfiguration wird in [T17 – Autonome Navigation mit Nav2]({{ '/tutorials/nav2.html' | relative_url }}) als Entwicklungsaufgabe erarbeitet.

<a href="https://docs.nav2.org/" target="_blank" rel="noopener noreferrer">Nav2 – offizielle Dokumentation</a>

## Alternative Verfahren

Die bestehenden MATLAB-Anleitungen bleiben erhalten und können zum Vergleich verwendet werden.

- [Offline-LiDAR-SLAM mit MATLAB]({{ '/tutorials/lidar/offline_lidar_slam_matlab.html' | relative_url }})
- [Online-LiDAR-SLAM mit MATLAB]({{ '/tutorials/lidar/online_lidar_slam_matlab.html' | relative_url }})
- [ArUco-Tags zur externen Lokalisierung]({{ '/laborinfrastruktur/aruco.html' | relative_url }})
