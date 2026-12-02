---
layout: default
title: T17 – Autonome Navigation mit Nav2
parent: Tutorials
nav_order: 17
---

# T17 – Autonome Navigation mit Nav2

**Themenbereich:** Autonome Navigation

[PDF herunterladen]({{ '/assets/pdf/tutorials/T17.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Konfiguriere Nav2 für den virtuellen Mobi und untersuche autonome Zielnavigation. Den virtuellen Mobi im Robotiklabor auf einer gespeicherten Karte lokalisieren und autonom zu Zielpositionen navigieren lassen. Die Mobi-spezifische Konfiguration ist selbst zu entwickeln.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Lokalisierung einrichten.
- Costmaps konfigurieren.
- Navigation prüfen.

## Voraussetzungen

- [Nav2 installieren]({{ '/ros2/nav2.html' | relative_url }})
- [T13 – Mobi im virtuellen Robotiklabor]({{ '/tutorials/mobi_im_robotiklabor.html' | relative_url }})
- [T15 – Karten speichern und laden]({{ '/tutorials/slam/karten.html' | relative_url }})

## Simulation vorbereiten

In jedem Terminal auf demselben Ubuntu-PC:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Domain 42 ausschließlich für lokale Simulation verwenden. Starte die in T13 entwickelte Integration. Prüfe `/clock`, `/scan`, `/odom`, `odom -> base_link` und den tatsächlichen LiDAR-Frame. Beende SLAM Toolbox vor AMCL, damit nicht zwei Nodes `map -> odom` veröffentlichen.

```bash
ros2 topic echo /clock --once
ros2 topic info /cmd_vel -v
ros2 run tf2_ros tf2_echo odom base_link --ros-args -p use_sim_time:=true
```

## Nav2 konfigurieren

```bash
mkdir -p ~/mobi_nav2
cp $(ros2 pkg prefix nav2_bringup)/share/nav2_bringup/params/nav2_params.yaml ~/mobi_nav2/nav2.yaml
nano ~/mobi_nav2/nav2.yaml
```

Arbeite die Konfiguration anhand des Robotermodells aus. Prüfe insbesondere:

| Parameterbereich | Aufgabe |
|---|---|
| Frames | map, odom und tatsächlicher Roboter-Frame |
| AMCL | Scan-Topic und Bewegungsmodell für Differentialantrieb |
| Costmaps | Roboterkontur, LaserScan, Inflation und Hindernisse |
| Controller | Zulässige Geschwindigkeiten und Beschleunigungen |
| Fahrbefehle | Topic, Nachrichtentyp und SI-Einheiten passend zur Simulation |
| Zeit | Simulationszeit für alle beteiligten Nodes |

Die Standardparameter sind keine geprüfte Mobi-Konfiguration. Ermittle die Abmessungen aus dem Modell und überprüfe die Fahrbefehlskette vor dem Start.

## Lokalisierung starten

Prüfe zunächst die verfügbaren Launch-Argumente:

```bash
ros2 launch nav2_bringup bringup_launch.py --show-args
```

Nach abgeschlossener Konfiguration und mit einer tatsächlich vorhandenen Karten-YAML (Beispielpfad ersetzen):

```bash
ros2 launch nav2_bringup bringup_launch.py \
  map:=$HOME/mobi_nav2/robotiklabor.yaml \
  params_file:=$HOME/mobi_nav2/nav2.yaml \
  use_sim_time:=true slam:=False autostart:=true
```

```bash
rviz2 --ros-args -p use_sim_time:=true
```

Fixed Frame `map` wählen, Map, LaserScan und TF hinzufügen. Mit **2D Pose Estimate** die tatsächliche Startpose schätzen. Prüfe, ob Scan und Karte übereinstimmen und `map -> odom` verfügbar ist. Für Zielvorgaben die Nav2-RViz-Konfiguration bzw. das Navigation2-Panel verwenden.

## Navigation testen

Erst nach Prüfung der Lokalisierung, Costmaps und Fahrbefehle ein nahes, freies Ziel wählen. Teleop während der autonomen Fahrt beenden. Ziel abbrechen können und Stillstand prüfen. Danach ein weiter entferntes Ziel mit Hindernissen testen.

```bash
ros2 action list -t
ros2 lifecycle get /amcl
ros2 lifecycle get /controller_server
```

**Erwartet** Aktive Lifecycle-Nodes, plausible Roboterpose, kollisionsfreier Pfad und kontrollierter Halt am Ziel. Bei Fehlern keine realen Roboter anschließen.

## Abgabe

Eigene YAML-Konfiguration, verwendete Karte, RViz2-Screenshot mit Pfad, dokumentierte Zielabweichung und Beschreibung eines Fehlers samt Lösung. Vergleiche zwei Inflationsradien bei unveränderter Roboterkontur.

[Nav2-Dokumentation](https://docs.nav2.org/){:target="_blank" rel="noopener noreferrer"}

## Erwartetes Ergebnis

Eine eigene Nav2-Konfiguration ermöglicht dokumentierte Navigationsversuche in der Simulation.

## Nächster Schritt

[T18 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }})
