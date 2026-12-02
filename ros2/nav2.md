---
layout: default
title: Nav2 installieren
parent: Entwicklungsumgebung
nav_order: 8
---

# Nav2 installieren

Optionale Erweiterung für Kartenspeicherung, Lokalisierung und autonome Navigation mit ROS2 Jazzy.

## Installation

```bash
sudo apt update
sudo apt install ros-jazzy-navigation2 ros-jazzy-nav2-bringup
```

## Installation prüfen

```bash
source /opt/ros/jazzy/setup.bash
ros2 pkg prefix nav2_bringup
ros2 pkg prefix nav2_map_server
ros2 pkg executables nav2_map_server
```

**Erwartet** Die Paketpfade und ausführbaren Programme, darunter `map_saver_cli`, werden angezeigt.

Die Installation allein ermöglicht noch keine autonome Fahrt. Dafür sind eine Mobi-spezifische Konfiguration, Odometrie, TF, Sensorik und eine geprüfte Fahrsteuerung erforderlich.

## Weiterführende Informationen

<a href="https://docs.nav2.org/" target="_blank" rel="noopener noreferrer">Offizielle Nav2-Dokumentation</a> · [Lokalisierung und Navigation]({{ '/slam/navigation.html' | relative_url }})

## Nächster Schritt

[MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }})
