---
layout: default
title: Static Peers einrichten
parent: Erste Schritte
nav_order: 5
---

# Static Peers einrichten

Die folgenden Einstellungen sind für `roblab01` und `mobi-sigma` im Laborprotokoll vom 19.11.2026 dokumentiert.

### Auf roblab01

```bash
nano ~/.bashrc
```

Folgenden Block eintragen beziehungsweise vorhandene ROS2-Einträge entsprechend anpassen.

```bash
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_fastrtps_cpp
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_STATIC_PEERS="10.94.160.56"
```

### Auf mobi-sigma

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

In `nano` mit `Ctrl+O`, `Enter` speichern und mit `Ctrl+X` schließen. **Auf beiden Geräten** aktivieren und prüfen.

```bash
source ~/.bashrc
printenv | grep -E '^(ROS_DOMAIN_ID|RMW_IMPLEMENTATION|ROS_AUTOMATIC_DISCOVERY_RANGE|ROS_STATIC_PEERS)='
```

Nach der Prüfung auf `mobi-sigma` mit `exit` zur Shell von `roblab01` zurückkehren. Die Befehle auf beiden Geräten jeweils in der passenden Sitzung ausführen.

**Erwartet** Domain `0`, `rmw_fastrtps_cpp`, `LOCALHOST` und jeweils die IP-Adresse des anderen Geräts. Einstellungen in `.bashrc` gelten nicht automatisch für systemd-Dienste.

Details unter [Static Peers für Mobi-Sigma]({{ '/ros2/static_peers_mobi_sigma.html' | relative_url }}).

## Nächster Schritt

[ROS2-Kommunikation prüfen]({{ '/setup/kommunikation_pruefen.html' | relative_url }})
