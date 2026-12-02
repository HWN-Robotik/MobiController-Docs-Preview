---
layout: default
title: T12 – Karten speichern und laden
parent: Tutorials
nav_order: 12
---

# T12 – Karten speichern und laden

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


## Nächster Schritt

[T13 – SLAM mit realem Mobi]({{ '/tutorials/slam/real.html' | relative_url }})
