---
layout: default
title: Simulation installieren
parent: Mobi – virtuell
nav_order: 1
---

# Simulation installieren

## Voraussetzungen

- Ubuntu 24.04 mit ROS2 Jazzy
- Gazebo Harmonic
- ROS2-Workspace `~/ros2_ws`

Die ROS2-Grundinstallation ist unter [Entwicklungsumgebung]({{ '/ros2/ros2.html' | relative_url }}) beschrieben.

## Benötigte Pakete installieren

```bash
sudo apt update
sudo apt install -y \
  git python3-colcon-common-extensions python3-rosdep \
  ros-jazzy-xacro ros-jazzy-robot-state-publisher \
  ros-jazzy-rviz2 ros-jazzy-ros-gz-sim ros-jazzy-ros-gz-bridge \
  ros-jazzy-rclpy ros-jazzy-sensor-msgs \
  ros-jazzy-teleop-twist-keyboard
```

Gazebo Harmonic muss zusätzlich gemäß der <a href="https://gazebosim.org/docs/harmonic/install_ubuntu/" target="_blank" rel="noopener noreferrer">offiziellen Gazebo-Anleitung</a> eingerichtet sein.

## Repository klonen

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/HWN-Robotik/mobi_sim_ultrasonic.git
```

## Paket bauen

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select mobi_sim_ultrasonic --symlink-install
source install/setup.bash
```

## Installation prüfen

```bash
ros2 pkg prefix mobi_sim_ultrasonic
```

**Erwartet** Ein Installationspfad des Pakets wird ausgegeben.

## Nächster Schritt

[Simulation starten und darstellen]({{ '/mobi_virtuell/starten.html' | relative_url }})
