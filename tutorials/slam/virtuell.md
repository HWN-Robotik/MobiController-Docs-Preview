---
layout: default
title: T14 – SLAM mit virtuellem Mobi
parent: Tutorials
nav_order: 14
---

# T14 – SLAM mit virtuellem Mobi

**Themenbereich:** Simulation, Kartierung und SLAM

[PDF herunterladen]({{ '/assets/pdf/tutorials/T14.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Erzeuge mit SLAM Toolbox eine Karte aus simulierten LiDAR-Daten.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Scan und TF prüfen.
- SLAM konfigurieren.
- Kartenaufbau beobachten.

## Simulation vorbereiten

Voraussetzung ist die [installierte Mobi-Simulation]({{ '/mobi_virtuell/installation.html' | relative_url }}). Verwende eine separate ROS-Domain ohne reale Roboter. Domain 42 ist ein Beispiel. Alle Simulations-Nodes laufen lokal auf demselben PC. Vor Fahrbefehlen die Teilnehmer mit `ros2 topic info /cmd_vel -v` prüfen. Setze in jedem Terminal dieselben Variablen:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

## Gazebo starten

Terminal 1:

```bash
ros2 launch mobi_sim_ultrasonic mobi_gazebo.launch.py
```

Die mitgelieferte Welt `empty.sdf` ist leer. Füge in Gazebo mehrere unbewegliche Hindernisse mit unterscheidbaren Konturen ein. Die Simulation muss laufen.

## Daten prüfen

Terminal 2:

```bash
ros2 topic echo /clock --once
ros2 topic echo /scan --once --qos-reliability best_effort
ros2 topic echo /odom --once
ros2 run tf2_ros tf2_echo base_link laser_frame --ros-args -p use_sim_time:=true
```

Beende `tf2_echo` mit Strg+C. Prüfe anschließend:

```bash
ros2 run tf2_ros tf2_echo odom base_link --ros-args -p use_sim_time:=true
```

## Fehlende Odometrie-Transformation ergänzen

Im aktuellen <a href="https://github.com/HWN-Robotik/mobi_sim_ultrasonic/blob/main/launch/mobi_gazebo.launch.py" target="_blank" rel="noopener noreferrer">Simulations-Launch</a> ist die Gazebo-TF-Bridge deaktiviert. Falls `odom → base_link` fehlt, prüfe in einem weiteren Terminal das Gazebo-Topic:

```bash
gz topic -l | grep /tf
gz topic -i -t /model/mobi/tf
```

Falls `/model/mobi/tf` mit Typ `gz.msgs.Pose_V` vorhanden ist, starte eine separate Bridge:

```bash
ros2 run ros_gz_bridge parameter_bridge   '/model/mobi/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V'   --ros-args -r /model/mobi/tf:=/tf
```

Prüfe `tf2_echo odom base_link` erneut. Nur eine Quelle darf diese Transformation veröffentlichen. Falls der Gazebo-Topic fehlt oder die Frames abweichen, muss die Simulationsanbindung zuerst korrigiert werden. Keine statische Ersatztransformation für einen beweglichen Roboter verwenden.

## SLAM starten

In einem neuen Terminal mit derselben ROS-Umgebung:

```bash
mkdir -p ~/mobi_slam
cp $(ros2 pkg prefix slam_toolbox)/share/slam_toolbox/config/mapper_params_online_async.yaml ~/mobi_slam/mapper.yaml
nano ~/mobi_slam/mapper.yaml
```

Passe im vorhandenen Block `slam_toolbox: / ros__parameters:` die folgenden Parameter an (keinen zweiten Block anlegen):

```yaml
    use_sim_time: true
    odom_frame: odom
    map_frame: map
    base_frame: base_link
    scan_topic: /scan
    mode: mapping
    max_laser_range: 8.0
```

```bash
ros2 launch slam_toolbox online_async_launch.py   slam_params_file:=$HOME/mobi_slam/mapper.yaml use_sim_time:=true
```

## Karte in RViz2 anzeigen

In einem weiteren Terminal:

```bash
rviz2 --ros-args -p use_sim_time:=true
```

Setze Fixed Frame auf `map`. Füge die Displays Map (`/map`), LaserScan (`/scan`) und TF hinzu. Falls die Scans fehlen, stelle Reliability auf Best Effort.

## Umgebung kartieren

In einem separaten Terminal derselben isolierten Domain:

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Fahre langsam an den Hindernissen entlang und kehre zum Startbereich zurück. Beobachte die Karte. Stoppe mit `k`.

**Erwartet** Die Karte wächst mit den Messungen; die Roboterposition verändert sich relativ zur Karte.

## Fehlersuche

| Problem | Prüfung |
| --- | --- |
| Keine Karte | `/scan`, `/clock` und vollständige TF-Kette prüfen |
| Karte verzerrt | Langsamer fahren; Hindernisse und TF-Quellen prüfen |
| RViz2 meldet fehlenden Frame | Fixed Frame und `use_sim_time` prüfen |

**Übung** Vergleiche die Karte vor und nach der Rückkehr zum Startbereich. Erkläre mögliche Unterschiede.

## Erwartetes Ergebnis

Bei vollständiger TF-Kette entsteht eine Belegungskarte auf /map.

## Nächster Schritt

[T15 – Karten speichern und laden]({{ '/tutorials/slam/karten.html' | relative_url }})
