---
layout: default
title: Gazebo installieren
parent: Entwicklungsumgebung
nav_order: 6
---

# Gazebo installieren

Optionale Erweiterung für die Simulation mit Mobi. Voraussetzung ist ROS2 Jazzy unter Ubuntu 24.04.

## Installation

```bash
sudo apt update
sudo apt install ros-jazzy-ros-gz
```

Das Paket installiert die ROS2-Gazebo-Integration für Gazebo Harmonic. Eine separate Gazebo-Installation ist bei diesem Installationsweg normalerweise nicht erforderlich.

## Installation prüfen

```bash
source /opt/ros/jazzy/setup.bash
gz sim --versions
ros2 pkg prefix ros_gz_bridge
ros2 pkg prefix ros_gz_sim
```

**Erwartet** Gazebo Sim 8 (Harmonic) und die Installationspfade der ROS2-Pakete werden angezeigt.

## Weiterführende Informationen

<a href="https://gazebosim.org/docs/harmonic/" target="_blank" rel="noopener noreferrer">Gazebo Harmonic</a> · <a href="https://github.com/gazebosim/ros_gz" target="_blank" rel="noopener noreferrer">ROS2-Gazebo-Integration</a>

[Mobi-Simulation installieren]({{ '/mobi_virtuell/installation.html' | relative_url }})

## Nächster Schritt

[SLAM Toolbox installieren]({{ '/ros2/slam_toolbox.html' | relative_url }})
