---
layout: default
title: T2 – RViz2 – ROS2-Daten visualisieren
parent: Tutorials
nav_order: 2
---

# T2 – RViz2 – ROS2-Daten visualisieren

**Themenbereich:** ROS2-Grundlagen und Visualisierung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T02.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Visualisiere Modell und Sensordaten des virtuellen Mobi in RViz2. Mit RViz2 ROS2-Sensordaten des virtuellen Mobi anzeigen und die Bedeutung von Topics, Frames und Displays kennenlernen.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Displays konfigurieren.
- Topics zuordnen.
- TF und Fixed Frame prüfen.

## ROS2-Kommunikation isolieren

Auf dem Simulations-PC in jedem beteiligten Terminal nach dem Laden der ROS2-Umgebung ausführen. Domain 42 ist ein Beispiel und darf nicht von realen Robotern verwendet werden.

```bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Simulation und alle ROS2-Nodes lokal auf demselben PC starten. Vor Fahrbefehlen mit `ros2 topic list` und `ros2 topic info /cmd_vel -v` prüfen, dass keine realen Roboter verbunden sind. Für reale Tests neue Terminals mit der Laborkonfiguration verwenden.

## Voraussetzungen

- Ubuntu 24.04 und ROS2 Jazzy mit RViz2.
- Das Paket `mobi_sim_ultrasonic` ist gemäß [Mobi – virtuell]({{ '/mobi_virtuell/mobi_virtuell.html' | relative_url }}) installiert.
- ROS2-Workspace `~/ros2_ws` wurde gebaut.

## 1. Simulation starten

Terminal 1

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch mobi_sim_ultrasonic mobi_gazebo.launch.py
```

Terminal 2 – Ultraschalldaten konvertieren

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run mobi_sim_ultrasonic ultrasonic_converter.py
```

**Erwartet** Die Simulation läuft und veröffentlicht ROS2-Daten.

## 2. RViz2 mit der Projektkonfiguration starten

Terminal 3

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rviz2 rviz2 -d ~/ros2_ws/src/mobi_sim_ultrasonic/rviz/mobi_ultrasonic.rviz --ros-args -p use_sim_time:=true
```

**Erwartet** Die RViz2-Oberfläche zeigt das Modell und die konfigurierten Sensordaten. Als `Fixed Frame` ist in der Projektkonfiguration `base_link` vorgesehen.

## 3. Anzeigen verstehen

| Element | Funktion |
|---|---|
| Fixed Frame | Bezugssystem für die Darstellung |
| Displays | Auswahl der angezeigten Daten |
| TF | Beziehungen zwischen Koordinatensystemen |
| LaserScan | LiDAR-Messungen, sofern veröffentlicht |
| Range | Ultraschallmessungen, sofern als Range-Topics vorhanden |

Öffne links die Liste **Displays**. Aktiviere und deaktiviere einzelne Anzeigen. Prüfe bei roten Statusmeldungen Topic, Nachrichtentyp und Fixed Frame.

## 4. Topics und Frames prüfen

In einem weiteren Terminal

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic list
ros2 topic list -t
ros2 topic echo /tf --once
```

**Aufgabe** Finde in `ros2 topic list -t` ein LiDAR- oder Ultraschall-Topic. Notiere den Namen und den Nachrichtentyp. Falls `/tf` keine Daten liefert, prüfe, ob die zugehörigen Nodes laufen.

## 5. Eigene Darstellung erstellen

1. Öffne RViz2 ohne gespeicherte Konfiguration mit `rviz2`.
2. Setze unter **Global Options** den Fixed Frame auf einen tatsächlich verfügbaren Frame, beispielsweise `base_link`.
3. Wähle **Add** und füge eine passende Anzeige hinzu, etwa `LaserScan`.
4. Wähle das passende Topic aus der Liste.
5. Speichere die Konfiguration über **File → Save Config As** unter einem eigenen Dateinamen.

**Erwartet** Die Anzeige aktualisiert sich bei neuen Sensordaten. Keine Datei im Repository überschreiben.

## Fehlersuche

| Problem | Prüfung |
|---|---|
| Keine Daten | `ros2 topic list` und laufende Simulation prüfen |
| Fixed-Frame-Fehler | Vorhandene Frames und TF prüfen |
| Ultraschall fehlt | Ultraschall-Konverter starten und Range-Topics prüfen |
| RViz2-Konfiguration fehlt | Pfad `~/ros2_ws/src/mobi_sim_ultrasonic/rviz/` kontrollieren |

## Erwartetes Ergebnis

Eine eigene RViz2-Konfiguration zeigt Modell und verfügbare Sensordaten.

## Nächster Schritt

[T3 – ROSboard – ROS2-Daten im Browser]({{ '/tutorials/rosboard.html' | relative_url }})
