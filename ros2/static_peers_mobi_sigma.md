---
nav_exclude: true
layout: default
title: Static Peers (Mobi-Sigma)
nav_order: 2
---

# Static Peers (Mobi-Sigma)

**Stand:** 19.11.2026 · **System:** ROS2 Jazzy / Fast DDS · **Status:** Kommunikation zwischen `roblab01` und `mobi-sigma` erfolgreich getestet.

Diese Anleitung dokumentiert die gezielte ROS2-Discovery zwischen dem Ubuntu-PC `roblab01` und dem Roboter `mobi-sigma`. Sie beruht auf dem Konfigurationsprotokoll *ROS 2 Static Peer: Ubuntu-PC ↔ Mobi-Sigma* vom 19.11.2026.

> **Hinweis zum Laborbetrieb:** Die IP-Adressen sind konkrete Werte dieser Laborinstallation. Vor Übernahme auf andere Geräte die IP-Adressen und die verwendete ROS2-Konfiguration prüfen.

## Geräte und Einstellungen

| Parameter | Ubuntu-PC `roblab01` | Roboter `mobi-sigma` |
| --- | --- | --- |
| IP-Adresse | `10.94.160.105` | `10.94.160.56` |
| ROS-Distribution | `jazzy` | `jazzy` |
| `ROS_DOMAIN_ID` | `0` | `0` |
| `RMW_IMPLEMENTATION` | `rmw_fastrtps_cpp` | `rmw_fastrtps_cpp` |
| `ROS_AUTOMATIC_DISCOVERY_RANGE` | `LOCALHOST` | `LOCALHOST` |
| `ROS_STATIC_PEERS` | `10.94.160.56` | `10.94.160.105` |

## Dauerhafte Konfiguration auf roblab01

In `/home/roblab/.bashrc` ist laut Protokoll folgender Block hinterlegt:

```bash
source /opt/ros/jazzy/setup.bash

export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_STATIC_PEERS="10.94.160.56"
```

## Dauerhafte Konfiguration auf mobi-sigma

In `/home/mobi/.bashrc` ist laut Protokoll folgender Block hinterlegt (zusätzlich zur bestehenden Nala-Completion):

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash

export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_STATIC_PEERS="10.94.160.105"
```

## Einstellungen aktivieren und überprüfen

Nach Änderungen in einem bestehenden Terminal auf dem jeweiligen Gerät:

```bash
source ~/.bashrc
printenv | grep -E '^(ROS_DOMAIN_ID|RMW_IMPLEMENTATION|ROS_AUTOMATIC_DISCOVERY_RANGE|ROS_STATIC_PEERS)='
```

Die ausgegebenen Werte mit der Tabelle oben vergleichen. Neue interaktive Bash-Sitzungen laden die Einstellungen automatisch.

## Erfolgreiche Funktionstests

### ROS-Nachrichtenaustausch

Auf `mobi-sigma` wurde ein Talker gestartet:

```bash
ros2 run demo_nodes_cpp talker
```

Auf `roblab01` wurde in einem separaten Terminal ein Listener gestartet:

```bash
ros2 run demo_nodes_cpp listener
```

**Ergebnis laut Protokoll:** Der Listener empfing Nachrichten.

### Topic-Discovery

Auf `roblab01` zeigte `ros2 topic list` unter anderem folgende Topics:

```text
/battery_state  /button  /cmd_vel  /encoders
/imu  /parameter_events  /pozyx  /rosout
/temperature  /ultra_ranges
```

## Hinweise und offene Prüfungen

- Beide Geräte müssen dieselbe `ROS_DOMAIN_ID` verwenden (hier `0`).
- `LOCALHOST` begrenzt die automatische Discovery; `ROS_STATIC_PEERS` enthält jeweils die IP-Adresse der Gegenstelle.
- **Static Peers sind keine Zugriffssperre** und garantieren keine vollständige Isolation von weiteren ROS2-Teilnehmern derselben Domain.
- Die IP-Adresse `10.94.160.105` des PCs muss stabil bleiben. Bei einer Änderung ist der Peer-Eintrag auf `mobi-sigma` anzupassen.
- Einstellungen in `~/.bashrc` gelten für interaktive Bash-Sitzungen, **nicht automatisch für über systemd gestartete ROS-Dienste**.
- Ein vollständiger Neustarttest sowie die Prüfung solcher Dienste sind laut Protokoll **noch nicht bestätigt**.

**Quelle:** Internes Konfigurationsprotokoll „ROS 2 Static Peer: Ubuntu-PC ↔ Mobi-Sigma“, 19.11.2026 (vom Projektteam bereitgestellt).
