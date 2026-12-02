---
layout: default
title: SLAM Toolbox installieren
parent: Entwicklungsumgebung
nav_order: 7
---

# SLAM Toolbox installieren

Optionale Erweiterung zur Kartierung und Lokalisierung mit ROS2 Jazzy.

## Installation

```bash
sudo apt update
sudo apt install ros-jazzy-slam-toolbox ros-jazzy-tf2-tools
```

## Installation prüfen

```bash
source /opt/ros/jazzy/setup.bash
ros2 pkg prefix slam_toolbox
ros2 pkg prefix tf2_tools
```

**Erwartet** Beide Installationspfade werden angezeigt.

Für die Kartierung werden Laserscans und ein vollständiger TF-Baum benötigt. Zum Speichern der Belegungskarte wird zusätzlich der Nav2 Map Server benötigt.

## Weiterführende Informationen

<a href="https://github.com/SteveMacenski/slam_toolbox" target="_blank" rel="noopener noreferrer">SLAM Toolbox</a> · [SLAM-Grundlagen]({{ '/slam/grundlagen.html' | relative_url }})

## Nächster Schritt

[Nav2 installieren]({{ '/ros2/nav2.html' | relative_url }})
