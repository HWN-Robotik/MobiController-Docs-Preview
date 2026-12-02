---
layout: default
title: Sensorfusion
parent: SLAM & Navigation
nav_order: 5
---

# Sensorfusion

## Extended Kalman Filter


Ein Extended Kalman Filter (EKF) kombiniert ein nichtlineares Bewegungsmodell mit Messungen und deren Unsicherheiten. Die Vorhersage propagiert Zustand und Kovarianz, die Messkorrektur gewichtet die Abweichung anhand der Messunsicherheit. Große Kovarianzen bedeuten geringeres Vertrauen. Korrelierte Messungen dürfen nicht ungeprüft doppelt fusioniert werden.

## ROS2-Anbindung

```text
Encoder -> Radodometrie -> /wheel/odom --+
                                         +--> EKF --> /odometry/filtered
IMU --------------------> /imu ---------+         --> TF odom -> base_link
```

Die Topic-Namen sind ein Vorschlag. Die Radodometrie-Node muss erst entwickelt werden. Sie veröffentlicht `nav_msgs/msg/Odometry` mit Zeitstempel, Frames, Pose, Twist und plausiblen Kovarianzen. IMU-Daten müssen in SI-Einheiten und mit korrektem Sensor-Frame vorliegen.

```bash
sudo apt install ros-jazzy-robot-localization
ros2 pkg prefix robot_localization
```

Bei Omniwheel-Antrieben auch die gemessene Quergeschwindigkeit berücksichtigen. Bei nicht holonomen Antrieben kann eine begründete Nullmessung für die Quergeschwindigkeit verwendet werden; bei starkem Schlupf deren Unsicherheit berücksichtigen.

Für einen ebenen Roboter sind `two_d_mode: true`, `world_frame: odom`, `odom_frame: odom` und `base_link_frame: base_link` typische Ausgangspunkte. Die Eingänge und ihre 15-elementigen Auswahlmasken müssen anhand der tatsächlich verfügbaren Messgrößen konfiguriert werden. Beispielsweise Radgeschwindigkeit und IMU-Gierrate fusionieren, statt dieselbe Encoderinformation mehrfach einzuspeisen. Nur eine Node darf `odom -> base_link` veröffentlichen; SLAM oder AMCL übernimmt `map -> odom`.

## Funktionsprüfung

```bash
ros2 topic info /odometry/filtered -v
ros2 topic echo /odometry/filtered --once
ros2 run tf2_ros tf2_echo odom base_link
```

Geradeausfahrt, Drehung und Rückkehr zum Start zunächst in der isolierten Simulation prüfen. Vergleiche Positions- und Winkelfehler vor und nach der Fusion. Am realen Mobi erst nach geprüfter Einheitenumrechnung und Freigabe fahren.

## Weiterführende Informationen

[robot_localization](https://docs.ros.org/en/jazzy/p/robot_localization/){:target="_blank" rel="noopener noreferrer"}


## Weitere Messquellen

LiDAR-SLAM oder AMCL kann die globale Transformation `map -> odom` liefern. ArUco kann nach Kamerakalibrierung eine externe Pose liefern. Globale Korrekturen und lokale kontinuierliche Odometrie getrennt behandeln; Zeitstempel, Frames und Kovarianzen prüfen.

## Nächster Schritt

[Lokalisierung und Navigation]({{ '/slam/navigation.html' | relative_url }})
