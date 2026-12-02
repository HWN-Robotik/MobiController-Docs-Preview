---
layout: default
title: Virtuelles Robotiklabor
parent: Infrastruktur
nav_order: 4
---

# Virtuelles Robotiklabor

Eigenständige Gazebo-Welt für Simulation, SLAM und Nav2. Das Robotermodell wird separat eingebunden.

[Repository robotiklabor_sim](https://github.com/HWN-Robotik/robotiklabor_sim){:target="_blank" rel="noopener noreferrer"}

## Laborgeometrie

| Eigenschaft | Wert |
|---|---|
| Innenmaße | 16 × 6 m (vorläufig) |
| Raumhöhe | 3 m (geschätzt) |
| Weltname | `robotiklabor` |
| Kartenauflösung | 0,05 m/Pixel |

Tische, Stühle, Roboterstationen, Schränke, geschlossene Eingangstür und zwei Säulen sind vereinfacht modelliert. Die gelbe Fläche markiert den Erfassungsbereich der Deckenkamera und ist befahrbar. Eine virtuelle Kamera ist noch nicht enthalten.

## Installation

Voraussetzungen sind ROS2 Jazzy und [Gazebo Harmonic]({{ '/ros2/gazebo.html' | relative_url }}).

```bash
source /opt/ros/jazzy/setup.bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
git clone https://github.com/HWN-Robotik/robotiklabor_sim.git
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select robotiklabor_sim
source install/setup.bash
```

## Laborwelt starten

```bash
ros2 launch robotiklabor_sim robotiklabor.launch.py
```

Erwartet wird die Laborwelt ohne Roboter. Geometrie und Laufzeit sind noch praktisch zu prüfen.

## Referenzkarte laden

Die Karte ist geometrisch erzeugt, nicht durch SLAM gemessen. Sie enthält keine Aufweitung um den Roboterradius.

Nach Installation von Nav2 in einem Terminal:

```bash
source ~/ros2_ws/install/setup.bash
ros2 run nav2_map_server map_server --ros-args -p yaml_filename:=$(ros2 pkg prefix --share robotiklabor_sim)/maps/robotiklabor.yaml
```

In einem zweiten Terminal:

```bash
source ~/ros2_ws/install/setup.bash
ros2 lifecycle set /map_server configure
ros2 lifecycle set /map_server activate
```

In RViz2 `Fixed Frame` auf `map` setzen und die Anzeige `Map` mit Topic `/map` hinzufügen. Dies allein erzeugt keine Lokalisierung.

## Mobi einbinden

Das separate [Mobi-Modell]({{ '/mobi_virtuell/mobi_virtuell.html' | relative_url }}) benötigt einen Launch mit auswählbarer Welt und angepassten weltabhängigen Bridge-Pfaden. Die gemeinsame Simulation ist noch nicht praktisch geprüft. Keine zweite Gazebo-Instanz für den Roboter starten.

Die Integration ist Gegenstand des Tutorials [Mobi im virtuellen Robotiklabor]({{ '/tutorials/mobi_im_robotiklabor.html' | relative_url }}).

## Nächster Schritt

[Pozyx]({{ '/laborinfrastruktur/pozyx.html' | relative_url }})
