---
layout: default
title: Static Peers einrichten
parent: Erste Schritte
nav_order: 5
---

# Static Peers einrichten

Die folgenden Einstellungen sind für `roblab01` und `mobi-sigma` im Laborprotokoll vom 19.11.2026 dokumentiert.

## Auf roblab01 konfigurieren

Auf dem Entwicklungs-PC öffnen.

```bash
nano ~/.bashrc
```

ROS2-Einstellungen eintragen oder vorhandene Einträge anpassen.

```bash
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_STATIC_PEERS="10.94.160.56"
```

Mit `Ctrl+O`, `Enter` speichern und mit `Ctrl+X` schließen. Auf `roblab01` aktivieren und prüfen.

```bash
source ~/.bashrc
printenv | grep -E '^(ROS_DOMAIN_ID|RMW_IMPLEMENTATION|ROS_AUTOMATIC_DISCOVERY_RANGE|ROS_STATIC_PEERS)='
```

**Erwartet** `ROS_STATIC_PEERS=10.94.160.56`, Domain `0`, `LOCALHOST` und `rmw_fastrtps_cpp`.

## Auf mobi-sigma konfigurieren

Von `roblab01` per SSH verbinden und dort die Konfiguration öffnen.

```bash
ssh mobi-sigma
nano ~/.bashrc
```

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_STATIC_PEERS="10.94.160.105"
```

Mit `Ctrl+O`, `Enter` speichern und mit `Ctrl+X` schließen. Auf `mobi-sigma` aktivieren und prüfen.

```bash
source ~/.bashrc
printenv | grep -E '^(ROS_DOMAIN_ID|RMW_IMPLEMENTATION|ROS_AUTOMATIC_DISCOVERY_RANGE|ROS_STATIC_PEERS)='
```

**Erwartet** `ROS_STATIC_PEERS=10.94.160.105`, Domain `0`, `LOCALHOST` und `rmw_fastrtps_cpp`.

Anschließend zur Shell von `roblab01` zurückkehren.

```bash
exit
```

Einstellungen in `.bashrc` gelten nicht automatisch für systemd-Dienste. Details unter [Static Peers für Mobi-Sigma]({{ '/ros2/static_peers_mobi_sigma.html' | relative_url }}).

## Nächster Schritt

[ROS2-Kommunikation prüfen]({{ '/setup/kommunikation_pruefen.html' | relative_url }})
