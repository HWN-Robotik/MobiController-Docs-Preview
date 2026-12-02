---
layout: default
title: T13 – Mobi im virtuellen Robotiklabor
parent: Tutorials
nav_order: 13
---

# T13 – Mobi im virtuellen Robotiklabor

**Themenbereich:** Simulation, Kartierung und SLAM

[PDF herunterladen]({{ '/assets/pdf/tutorials/T13.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Integriere virtuelles Labor und Mobi in einer eigenen Startkonfiguration. Entwickle eine gemeinsame Startkonfiguration für das virtuelle Robotiklabor und den virtuellen Mobi. Die beiden Simulationspackages bleiben unabhängig. Die Integration ist deine Aufgabe.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Launch-Dateien analysieren.
- Welt und Roboter starten.
- Sensoren und TF prüfen.

## Voraussetzungen

- Ubuntu 24.04, ROS2 Jazzy und Gazebo Harmonic
- [ROS2-Workspace]({{ '/ros2/workspace.html' | relative_url }})
- [Mobi-Simulation]({{ '/mobi_virtuell/installation.html' | relative_url }})
- [Virtuelles Robotiklabor]({{ '/laborinfrastruktur/robotiklabor.html' | relative_url }})
- [TF-Grundlagen]({{ '/slam/tf.html' | relative_url }})

## 1. Workspace vorbereiten

Installiere beide Packages nach den verlinkten Anleitungen. Verwende eine separate ROS-Domain ohne reale Roboter. Domain 42 ist ein Beispiel. Alle Simulations-Nodes laufen lokal auf demselben PC. Vor Fahrbefehlen die Teilnehmer mit `ros2 topic info /cmd_vel -v` prüfen. In jedem Terminal:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Wähle bei Bedarf eine andere freie Domain. Prüfe, dass keine realen Roboter erreichbar sind.

```bash
ros2 pkg prefix mobi_sim_ultrasonic
ros2 pkg prefix robotiklabor_sim
```

**Erwartet** Beide Installationspfade werden angezeigt.

## 2. Launch-Dateien analysieren

Öffne den Workspace in Visual Studio Code:

```bash
code ~/ros2_ws
```

Untersuche `mobi_sim_ultrasonic/launch/mobi_gazebo.launch.py` und `robotiklabor_sim/launch/robotiklabor.launch.py` unter `src/`.

Ermittle, wie Gazebo gestartet, das Robotermodell erzeugt und die ROS2-Bridge konfiguriert wird. Notiere fest eingetragene Weltnamen, Topic-Pfade und Startpositionen.

## 3. Laborwelt prüfen

```bash
ros2 launch robotiklabor_sim robotiklabor.launch.py
```

```bash
gz service -l | grep /world/
gz topic -l
```

**Erwartet** Die Welt `robotiklabor` läuft ohne Mobi. Ermittle einen freien Startbereich anhand der Geometrie. Beende die Simulation vor dem nächsten Schritt mit Strg+C.

## 4. Integration entwickeln

Erstelle ein eigenes Integrationspackage im Workspace. Verwende beispielsweise `ament_cmake` und installiere deine Launch-Dateien über `CMakeLists.txt`. Deklariere die verwendeten Laufzeitabhängigkeiten in `package.xml`.

Entwickle eine Launch-Datei mit folgenden Anforderungen:

- Auswahl der Welt und des zugehörigen Weltnamens
- Einstellbare Startposition `x`, `y`, `z` und Orientierung `yaw`
- Genau eine Gazebo-Instanz mit genau einem Mobi
- Start von Robotermodell, Robot State Publisher und erforderlichen Bridges
- Anpassung weltabhängiger Gazebo-Topics und Dienste
- Simulationszeit für zeitabhängige ROS2-Nodes

**Hinweis** Untersuche `DeclareLaunchArgument`, `LaunchConfiguration`, `FindPackageShare` und `ros_gz_sim create`. Der bestehende Mobi-Launch startet selbst Gazebo. Starte ihn nicht unverändert zusätzlich zur Laborwelt. Prüfe die verfügbaren Spawn-Optionen mit `ros2 run ros_gz_sim create --help`.

Die konkrete Implementierung bleibt deine Aufgabe. Falls Änderungen am Mobi-Launch nötig sind, arbeite in einem eigenen Branch oder Fork.

## 5. Schnittstellen prüfen

Starte deine Integration. Prüfe in einem weiteren Terminal:

```bash
ros2 topic list
ros2 topic echo /clock --once
ros2 topic echo /scan --once --qos-reliability best_effort
ros2 topic echo /odom --once
ros2 run tf2_ros tf2_echo odom base_link --ros-args -p use_sim_time:=true
```

Beende laufende Prüfbefehle mit Strg+C. Ermittle den LiDAR-Frame aus `header.frame_id` der Scan-Nachricht und prüfe seine Transformation zu `base_link`. Prüfe auch die sechs Ultraschall-Topics und starte bei Bedarf den vorhandenen Ultraschall-Konverter.

**Erwartet** Sensordaten und Odometrie sind verfügbar. Die TF-Kette ist vollständig. Jede dynamische Transformation hat nur eine Quelle. Eine statische Ersatztransformation für `odom → base_link` ist nicht zulässig.

## 6. Fahrtest in der Simulation

Starte RViz2 mit Simulationszeit und zeige Robotermodell, LaserScan und TF an. Prüfe vor dem Start von Teleop, dass `/cmd_vel` ausschließlich zur Simulation führt.

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

Fahre langsam durch freie Bereiche. Stoppe mit `k`. Prüfe die Reaktion der Sensoren und die Veränderung der Odometrie. Beende Teleop mit Strg+C.

## 7. Kartierung und Vergleich

Verwende [SLAM mit virtuellem Mobi]({{ '/tutorials/slam/virtuell.html' | relative_url }}), jedoch mit deiner Labor-Simulation anstelle der leeren Welt. Speichere die erzeugte Karte nach [Karten speichern und laden]({{ '/tutorials/slam/karten.html' | relative_url }}).

Vergleiche sie mit `maps/robotiklabor.yaml` und der zugehörigen Referenzkarte aus `robotiklabor_sim`. Berücksichtige unterschiedliche Kartenursprünge, Orientierung und Auflösung. Lade die Referenzkarte separat, nicht gleichzeitig als zweiten Publisher auf `/map`.

## Abgabe und Erfolgskriterien

- Integrationspackage mit Launch-Datei und README
- Dokumentierter Startbefehl und gewählte Startposition
- Screenshot von Gazebo und RViz2
- Nachweis der Topics und TF-Kette
- Gespeicherte SLAM-Karte und kurzer Vergleich mit der Referenzkarte
- Beschreibung aufgetretener Fehler und ihrer Behebung

**Prüfstatus** Die gemeinsame Simulation wurde noch nicht praktisch getestet. Dokumentiere Abweichungen von den erwarteten Ergebnissen.

## Erwartetes Ergebnis

Ein eigenes Integrationspackage startet den Mobi im Labor; Fahrtest und Kartenvergleich sind dokumentiert.

## Nächster Schritt

[T14 – SLAM mit virtuellem Mobi]({{ '/tutorials/slam/virtuell.html' | relative_url }})
