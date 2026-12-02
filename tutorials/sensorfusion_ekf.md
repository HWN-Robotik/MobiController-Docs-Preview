---
layout: default
title: T11 – Sensorfusion mit EKF
parent: Tutorials
nav_order: 11
---

# T11 – Sensorfusion mit EKF

**Themenbereich:** Kinematik und Positionsbestimmung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T11.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Kombiniere Radodometrie und IMU mittels EKF und untersuche die Qualität der Schätzung. Kombiniere Radodometrie und IMU mit einem Extended Kalman Filter (EKF). Untersuche, ob die fusionierte Odometrie gegenüber der reinen Radodometrie genauer und robuster ist. Entwickle eine eigene Konfiguration für das zugeteilte Fahrwerk.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Kovarianzen bestimmen.
- Robot_localization konfigurieren.
- Odometrie vergleichen.

## Voraussetzungen

- ROS2 Jazzy und [Workspace]({{ '/ros2/workspace.html' | relative_url }})
- [T10 – Kinematik und Radodometrie]({{ '/tutorials/radodometrie.html' | relative_url }})
- [Sensorfusion]({{ '/slam/sensorfusion.html' | relative_url }}) und [Koordinatensysteme und TF]({{ '/slam/tf.html' | relative_url }})
- Optional [T12 – Positionsbestimmung mit ArUco]({{ '/tutorials/aruco_position.html' | relative_url }}) für unabhängige Referenzmessungen

## 1. Entwicklungsumgebung vorbereiten

Auf dem Ubuntu-PC:

```bash
sudo apt update
sudo apt install ros-jazzy-robot-localization
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 pkg prefix robot_localization
```

Für lokale Tests mit aufgezeichneten oder synthetischen Daten in jedem beteiligten Terminal:

```bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Domain 42 nicht für reale Roboter verwenden. Für Gazebo oder Bag-Wiedergabe mit `/clock` müssen alle beteiligten Nodes dieselbe Simulationszeit verwenden. Für Live-Daten ohne `/clock` bleibt `use_sim_time` deaktiviert.

## 2. Eingangsdaten prüfen

Starte deine Radodometrie aus T10 mit deaktivierter TF-Ausgabe. Stelle IMU-Daten bereit, beispielsweise aus einer zuvor aufgezeichneten Bag. Die Simulation liefert nicht zwingend dieselben Schnittstellen wie der reale Mobi.

```bash
ros2 topic info /wheel/odom -v
ros2 topic echo /wheel/odom --once
ros2 topic hz /wheel/odom
ros2 topic info /imu -v
ros2 topic echo /imu --once
ros2 topic hz /imu
```

Beende Frequenzmessungen mit `Ctrl+C`. Erwartet werden `nav_msgs/msg/Odometry` und `sensor_msgs/msg/Imu` mit gültigen Zeitstempeln. Prüfe Einheiten (m, s, rad), Vorzeichen, Frames und Kovarianzen. IMU-Daten müssen der ROS-Konvention entsprechen. Fehlende Messgrößen nicht als gültige Nullmessungen interpretieren. Eine IMU-Kovarianz mit erstem Element -1 kennzeichnet eine nicht verfügbare Messgröße.

Ermittle den tatsächlichen IMU-Frame aus dem Header und prüfe dessen Transformation zu `base_link`. Ersetze den Beispielnamen `imu_link` bei Bedarf:

```bash
ros2 run tf2_ros tf2_echo base_link imu_link
```

Falls die Transformation fehlt, ermittle die reale Montagepose und ergänze sie im Robotermodell oder über eine statische TF-Quelle. Keine unbekannte Montagepose durch eine Nulltransformation ersetzen.

## 3. Messunsicherheiten bestimmen

Zeichne Daten im Stillstand und bei wiederholten definierten Bewegungen auf. Bestimme Mittelwert, Varianz und mögliche systematische Fehler der Radgeschwindigkeiten und IMU-Gierrate. Verwende SI-Einheiten; Varianzen haben die quadrierte Einheit der Messgröße. Berücksichtige Schlupf und zeitliche Korrelation. Stillstandsmessungen allein reichen nicht zur Bestimmung der Unsicherheit während der Fahrt.

| Fahrwerk | Besonderheit |
|---|---|
| Q1 | Gemessene Querbewegung berücksichtigen |
| Q2 | Rollengeometrie und Kinematik aus T10 bestätigen; Querbewegung berücksichtigen |
| C2 | Seitlichen Schlupf und effektive Spurweite berücksichtigen |
| L1 | Kettenschlupf und effektive Spurweite berücksichtigen |

## 4. EKF konfigurieren

Erstelle im Workspace ein eigenes Konfigurationspackage mit `ament_cmake` und Abhängigkeit von `robot_localization`. Lege `config/ekf.yaml` an und installiere den Konfigurationsordner über `CMakeLists.txt`. Verwende folgende Grundstruktur als Ausgangspunkt, nicht als vollständige Konfiguration:

```yaml
ekf_filter_node:
  ros__parameters:
    frequency: 30.0
    two_d_mode: true
    map_frame: map
    odom_frame: odom
    base_link_frame: base_link
    world_frame: odom
    publish_tf: true
    odom0: /wheel/odom
    imu0: /imu
```

Ergänze `odom0_config` und `imu0_config` als Listen mit jeweils 15 booleschen Werten in dieser Reihenfolge:

```text
x, y, z, roll, pitch, yaw,
vx, vy, vz, vroll, vpitch, vyaw,
ax, ay, az
```

Wähle zunächst Radgeschwindigkeiten und IMU-Gierrate anhand der tatsächlich verfügbaren Messgrößen. Bei holonomen Antrieben auch die gemessene Quergeschwindigkeit berücksichtigen. Bei Skid-Steer eine Null-Quergeschwindigkeit nur mit begründeter Unsicherheit als Messung verwenden. Encoderpose und daraus abgeleitete Geschwindigkeit nicht ungeprüft doppelt fusionieren. Beschleunigung erst nach Prüfung von Orientierung, Gravitation und Bias einbeziehen.

Begründe die Auswahlmasken, Frequenz und Kovarianzen. Variiere die Prozessrauschkovarianz erst nach einem dokumentierten Basistest. Verwende die [robot_localization-Dokumentation](https://docs.ros.org/en/jazzy/p/robot_localization/){:target="_blank" rel="noopener noreferrer"} als Referenz.

## 5. Filter starten und TF prüfen

Speichere die vollständige Konfiguration für den ersten Test als `~/ekf.yaml` oder passe den Pfad an:

```bash
ros2 run robot_localization ekf_node --ros-args \
  -r __node:=ekf_filter_node --params-file ~/ekf.yaml
```

Bei Wiedergabe mit `/clock` zusätzlich `-p use_sim_time:=true` verwenden. Prüfe in einem zweiten Terminal:

```bash
ros2 topic info /odometry/filtered -v
ros2 topic echo /odometry/filtered --once
ros2 topic hz /odometry/filtered
ros2 run tf2_ros tf2_echo odom base_link
ros2 run tf2_tools view_frames
```

Erwartet werden eine kontinuierliche gefilterte Odometrie, plausible Kovarianzen und eine gültige dynamische Transformation. Nur der EKF darf in diesem Aufbau `odom -> base_link` veröffentlichen. Deaktiviere konkurrierende TF-Quellen, etwa die Radodometrie oder die Gazebo-Bridge für diese Transformation. SLAM oder AMCL ist später für `map -> odom` zuständig.

## 6. Vergleich in RViz2

Starte `rviz2` mit derselben ROS-Konfiguration und Zeitbasis. Wähle `odom` als Fixed Frame und füge zwei Odometry-Anzeigen für `/wheel/odom` und `/odometry/filtered` hinzu. Verwende unterschiedliche Farben. Vergleiche beide Ausgaben bei identischen Eingangsdaten.

| Test | Erwartetes Ergebnis |
|---|---|
| Stillstand | Keine ausgeprägte künstliche Bewegung |
| Geradeausfahrt | Plausible Längsbewegung und Orientierung |
| Drehung | Plausible Gierrate und Winkeländerung |
| Seitwärtsfahrt (Q1/Q2) | Gemessene Querbewegung bleibt erhalten |
| Geschlossene Strecke | Rückkehrfehler messbar |
| IMU-Ausfall in Testdaten | Verhalten und Unsicherheit nachvollziehbar |

Eine Verbesserung ist nicht garantiert. Vergleiche mindestens zwei begründete Konfigurationen mit derselben Bag. Bei Bedarf zeichne die beiden Odometrie-Topics, IMU und TF auf:

```bash
ros2 bag record /wheel/odom /imu /odometry/filtered /tf /tf_static
```

## 7. Genauigkeit bewerten

Verwende unabhängige Referenzmessungen, beispielsweise ArUco nach T12. Transformiere Referenz und Odometrie in einen gemeinsamen Frame und ordne die Zeitstempel zu. Vergleiche Positions-RMSE, Winkelfehler (mit Winkelumbruch) und Rückkehrfehler. ArUco dient hier nur als Referenz, nicht als zusätzlicher EKF-Eingang. Dokumentiere auch Fälle, in denen die Fusion schlechter abschneidet.

Reale Fahrtests erst nach Freigabe, geprüfter Einheitenumrechnung aus T5 und sicherem Fahrbereich. Verwende dafür die reale ROS-Konfiguration aus Erste Schritte statt der Simulationsdomain. Der EKF selbst sendet keine Fahrbefehle.

## Abgabe

- Eigenes Konfigurationspackage mit YAML und reproduzierbarer Startanleitung
- Begründete Auswahlmasken, Messunsicherheiten und TF-Baum
- RViz2-Vergleich und Messwerttabelle für mindestens zwei Filterkonfigurationen
- Fehleranalyse und Bewertung der Grenzen des verwendeten Modells

## Erwartetes Ergebnis

Eine reproduzierbare Konfiguration liefert /odometry/filtered und dokumentierte Vergleichsmessungen.

## Nächster Schritt

[T12 – Positionsbestimmung mit ArUco]({{ '/tutorials/aruco_position.html' | relative_url }})
