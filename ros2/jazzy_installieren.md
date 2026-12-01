---
layout: default
title: ROS2 installieren
parent: Entwicklungsumgebung
nav_order: 3
---

# ROS2 installieren

Voraussetzungen sind Ubuntu 24.04 und die abgeschlossene [Systemeinrichtung]({{ '/ros2/system_einrichten.html' | relative_url }}). Die vollständige Installation beschreibt die <a href="https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html" target="_blank" rel="noopener noreferrer">offizielle ROS2-Jazzy-Anleitung</a>.

## ROS2 und Entwicklungswerkzeuge installieren

```bash
sudo apt update
sudo apt install ros-jazzy-desktop ros-dev-tools
```

## ROS2 aktivieren

```bash
source /opt/ros/jazzy/setup.bash
```

Einmalig für neue Bash-Terminals eintragen, falls noch nicht vorhanden:

```bash
nano ~/.bashrc
```

Folgende Zeile am Ende ergänzen:

```bash
source /opt/ros/jazzy/setup.bash
```

Danach die Konfiguration laden:

```bash
source ~/.bashrc
```

## Installation prüfen

```bash
echo $ROS_DISTRO
```

**Erwartet** `jazzy`.

Zwei Terminals öffnen und jeweils ROS2 aktivieren, falls erforderlich.

**Terminal 1**

```bash
ros2 run demo_nodes_cpp talker
```

**Terminal 2**

```bash
ros2 run demo_nodes_cpp listener
```

**Erwartet** Der Listener empfängt Nachrichten. Beide Programme mit `Strg+C` beenden.

## Nächster Schritt

[ROS2-Workspace einrichten]({{ '/ros2/workspace.html' | relative_url }})
