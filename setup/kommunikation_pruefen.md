---
layout: default
title: ROS2-Kommunikation prüfen
parent: Erste Schritte
nav_order: 6
---

# ROS2-Kommunikation prüfen

## micro-ROS Agent auf mobi-sigma prüfen

Der Agent startet auf `mobi-sigma` automatisch. Von `roblab01` aus verbinden und den Prozess auf dem Mobi prüfen. Der Prozessname muss zum installierten Agenten passen.

```bash
ssh mobi-sigma
```

```bash
pgrep -af micro_ros_agent
```

**Erwartet** Ein laufender Agent-Prozess. Falls er fehlt, vorübergehend in einem eigenen SSH-Terminal starten.

```bash
ros2 run micro_ros_agent micro_ros_agent serial --dev /dev/stm32usb
```

Das Terminal bei manuellem Start geöffnet lassen. Den Agenten nicht parallel doppelt starten. **Noch zu prüfen** Name des automatischen Dienstes und dessen Neustartbefehl. Ein RESET ist nicht pauschal erforderlich.

Für den folgenden Test in einem separaten Terminal auf `roblab01` arbeiten.

## Topics und Nachrichtenaustausch

Auf `roblab01` in einem neuen Terminal prüfen.

```bash
source ~/.bashrc
ros2 topic list
```

**Erwartet** Unter anderem `/cmd_vel`, `/imu` und `/battery_state`, sofern die entsprechenden Mobi-Nodes laufen.

Für den Kommunikationstest auf `mobi-sigma` in einer SSH-Sitzung starten (bei Bedarf erneut mit `ssh mobi-sigma` verbinden).

```bash
ros2 run demo_nodes_cpp talker
```

Auf `roblab01` in einem zweiten Terminal starten.

```bash
ros2 run demo_nodes_cpp listener
```

**Erwartet** Auf `roblab01` erscheinen fortlaufend empfangene Nachrichten, beispielsweise `I heard: [Hello World: 1]`. Beide Programme mit `Ctrl+C` beenden.

## Nächster Schritt

[Erster Test mit Teleop Keyboard]({{ '/setup/teleop_test.html' | relative_url }})
