---
layout: default
title: T15 – Karten speichern und laden
parent: Tutorials
nav_order: 15
---

# T15 – Karten speichern und laden

**Themenbereich:** Simulation, Kartierung und SLAM

[PDF herunterladen]({{ '/assets/pdf/tutorials/T15.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Speichere eine SLAM-Karte und lade sie unabhängig von der Kartierung erneut.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Karte exportieren.
- YAML interpretieren.
- Map Server aktivieren.

## ROS2-Kommunikation isolieren

Auf dem Simulations-PC in jedem beteiligten Terminal nach dem Laden der ROS2-Umgebung ausführen. Domain 42 ist ein Beispiel und darf nicht von realen Robotern verwendet werden.

```bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Simulation und alle ROS2-Nodes lokal auf demselben PC starten. Vor Fahrbefehlen mit `ros2 topic list` und `ros2 topic info /cmd_vel -v` prüfen, dass keine realen Roboter verbunden sind. Für reale Tests neue Terminals mit der Laborkonfiguration verwenden.

## Karte speichern

Voraussetzung ist der Map Server aus der [Nav2-Installation]({{ '/ros2/nav2.html' | relative_url }}).

Während SLAM läuft, in einem Terminal derselben ROS-Domain:

```bash
mkdir -p ~/mobi_maps
ros2 run nav2_map_server map_saver_cli -f ~/mobi_maps/labor_sim
ls -l ~/mobi_maps
```

**Erwartet** `labor_sim.yaml` und `labor_sim.pgm` sind vorhanden. Die YAML-Datei enthält Auflösung, Ursprung und Bildpfad.

## Karte laden

Beende SLAM und starte in derselben Umgebung den Map Server:

```bash
ros2 run nav2_map_server map_server --ros-args -p yaml_filename:=$HOME/mobi_maps/labor_sim.yaml -p use_sim_time:=true
```

In einem weiteren Terminal:

```bash
ros2 lifecycle set /map_server configure
ros2 lifecycle set /map_server activate
```

In RViz2 Fixed Frame `map` und Map-Display `/map` wählen. Bei Bedarf Durability auf Transient Local setzen. Eine geladene Karte allein lokalisiert den Roboter nicht.

Für die Fortsetzung einer SLAM-Sitzung wird zusätzlich der serialisierte Pose-Graph benötigt. Eine Bildkarte allein reicht hierfür nicht.

## Erwartetes Ergebnis

PGM und YAML liegen vor und die geladene Karte erscheint in RViz2.

## Nächster Schritt

[T16 – SLAM mit realem Mobi]({{ '/tutorials/slam/real.html' | relative_url }})
