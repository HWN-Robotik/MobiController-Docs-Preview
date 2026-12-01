---
layout: default
title: ROS2-Kommunikation prüfen
parent: Erste Schritte
nav_order: 6
---

# ROS2-Kommunikation prüfen

### micro-ROS Agent

Der Agent startet auf `mobi-sigma` automatisch. In der SSH-Sitzung prüfen. Der Prozessname muss zum installierten Agenten passen.

```bash
pgrep -af micro_ros_agent
```

**Erwartet** Ein laufender Agent-Prozess. Falls er fehlt, vorübergehend in einem eigenen SSH-Terminal starten.

```bash
ros2 run micro_ros_agent micro_ros_agent serial --dev /dev/stm32usb
```

Das Terminal geöffnet lassen. **Noch zu prüfen** Name des automatischen Dienstes und dessen Neustartbefehl. Den Agenten nicht parallel doppelt starten. Die ältere Agent-Anleitung beschreibt einen manuellen Start; für `mobi-sigma` gilt der automatische Start. Ein RESET ist nicht pauschal erforderlich.

### Topics und Nachrichtenaustausch

Auf `roblab01` in einem neuen Terminal prüfen.

```bash
source ~/.bashrc
ros2 topic list
```

**Erwartet** Unter anderem `/cmd_vel`, `/imu` und `/battery_state`, sofern die entsprechenden Mobi-Nodes laufen.

Für einen gezielten Kommunikationstest auf `mobi-sigma` starten.

```bash
ros2 run demo_nodes_cpp talker
```

Auf `roblab01` in einem zweiten Terminal starten.

```bash
ros2 run demo_nodes_cpp listener
```

**Erwartet** Der Listener empfängt Nachrichten. Beide Programme mit `Ctrl+C` beenden.

## Nächster Schritt

[Erster Test mit Teleop Keyboard]({{ '/setup/teleop_test.html' | relative_url }})
