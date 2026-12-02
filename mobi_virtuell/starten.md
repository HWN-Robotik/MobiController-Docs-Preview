---
layout: default
title: Simulation starten und darstellen
parent: Mobi – virtuell
nav_order: 2
---

# Simulation starten und darstellen

Gazebo simuliert den Roboter und seine Sensoren. RViz2 visualisiert die ROS2-Daten. Beide Programme haben unterschiedliche Aufgaben.

## ROS2-Kommunikation isolieren

Auf dem Simulations-PC in jedem beteiligten Terminal nach dem Laden der ROS2-Umgebung ausführen. Domain 42 ist ein Beispiel und darf nicht von realen Robotern verwendet werden.

```bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Simulation und alle ROS2-Nodes lokal auf demselben PC starten. Vor Fahrbefehlen mit `ros2 topic list` und `ros2 topic info /cmd_vel -v` prüfen, dass keine realen Roboter verbunden sind. Für reale Tests neue Terminals mit der Laborkonfiguration verwenden.

## Gazebo starten

Terminal 1

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch mobi_sim_ultrasonic mobi_gazebo.launch.py
```

**Erwartet** Gazebo öffnet die Welt `empty.sdf` mit dem virtuellen Mobi.

## Ultraschall-Konverter starten

Terminal 2

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run mobi_sim_ultrasonic ultrasonic_converter.py
```

Der Konverter veröffentlicht sechs Entfernungsmessungen als `sensor_msgs/msg/Range`.

## RViz2 starten

Terminal 3

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rviz2 rviz2 \
  -d ~/ros2_ws/src/mobi_sim_ultrasonic/rviz/mobi_ultrasonic.rviz \
  --ros-args -p use_sim_time:=true
```

**Erwartet** Robotermodell, LiDAR und Ultraschall-Messkegel werden angezeigt. Die mitgelieferte Konfiguration verwendet `base_link` als Fixed Frame.

## Roboter mit der Tastatur steuern

Terminal 4

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

| Taste | Funktion |
| --- | --- |
| `i` | Vorwärts |
| `,` | Rückwärts |
| `j` | Links drehen |
| `l` | Rechts drehen |
| `k` | Stoppen |

Das Teleop-Terminal muss aktiv sein. Langsam fahren und die Darstellung in Gazebo und RViz2 beobachten.

## Programme beenden

In jedem der vier Terminals `Strg + C` drücken.

## Nächster Schritt

[Sensoren und ROS2-Topics]({{ '/mobi_virtuell/sensoren.html' | relative_url }})
