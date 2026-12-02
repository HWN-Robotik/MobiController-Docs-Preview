---
layout: default
title: T8 – LiDAR einrichten
parent: Tutorials
nav_order: 8
---

# T8 – LiDAR einrichten

**Themenbereich:** Sensorik
{: .no_toc }

[PDF herunterladen]({{ '/assets/pdf/tutorials/T08.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Richte den LiDAR-Treiber ein und prüfe die Lasermessungen.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Treiber bauen.
- Scan-Nachrichten prüfen.
- Messdaten visualisieren.

## Slamtec LiDAR A2M8

{: .note }
**Hinweis:** Wird nur auf dem Mobi benötigt.

## Repository herunterladen

In den `src`-Ordner des ROS-2-Workspaces wechseln:

```bash
cd ~/ros2_ws/src
```

Repository klonen:

```bash
git clone https://github.com/Slamtec/sllidar_ros2.git
```

---

## Package bauen

Zurück in den Workspace:

```bash
cd ~/ros2_ws
```

Package bauen:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select sllidar_ros2
```

Anschließend den Workspace sourcen:

```bash
source ~/ros2_ws/install/setup.bash
```

> **Hinweis:** Nach jedem neuen Terminal muss der Workspace erneut mit `source ~/ros2_ws/install/setup.bash` geladen werden, sofern dies nicht automatisch über die `.bashrc` erfolgt.

Optional dauerhaft eintragen:

```bash
echo 'source ~/ros2_ws/install/setup.bash' >> ~/.bashrc
```

---

## Installation überprüfen

Überprüfen, ob die ausführbaren Nodes des Packages gefunden werden:

```bash
ros2 pkg executables sllidar_ros2
```

---

## LiDAR starten

Gerätepfad und Baudrate anhand des tatsächlichen Modells prüfen. Die folgenden Werte sind ein Beispiel; insbesondere die Baudrate des A2M8 muss bestätigt werden.

Für einen LiDAR auf `/dev/ttyUSB0` mit einer Baudrate von `115200`:

```bash
ros2 run sllidar_ros2 sllidar_node --ros-args \
  -p serial_port:=/dev/ttyUSB0 \
  -p serial_baudrate:=115200
```

## Funktionsprüfung

`ros2 topic echo /scan --once --qos-reliability best_effort` ausführen. Der Treiberbuild und die Gerätekonfiguration sind unter Jazzy noch praktisch zu prüfen.

## Erwartetes Ergebnis

Das Scan-Topic liefert nachvollziehbare Entfernungsdaten.

## Nächster Schritt

[T9 – USB-Webcam einrichten]({{ '/tutorials/webcam.html' | relative_url }})
