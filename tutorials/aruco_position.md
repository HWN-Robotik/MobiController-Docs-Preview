---
layout: default
title: T12 – Positionsbestimmung mit ArUco
parent: Tutorials
nav_order: 12
---

# T12 – Positionsbestimmung mit ArUco

**Themenbereich:** Kinematik und Positionsbestimmung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T12.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Bestimme Position und Orientierung des Mobi aus dem Bild der Deckenkamera. Position und Orientierung des Mobi aus dem Bild der Deckenkamera in metrischen Laborkoordinaten bestimmen. Die Kalibrierung und Auswertung sind selbst zu implementieren.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Marker erkennen.
- Kamera kalibrieren.
- Laborkoordinaten bestimmen.

## Voraussetzungen

- [Deckenkamera]({{ '/laborinfrastruktur/deckenkamera.html' | relative_url }})
- [ArUco-Tags]({{ '/laborinfrastruktur/aruco.html' | relative_url }})
- Zugang zum Labornetz, Python-Umgebung mit OpenCV und vermessene Referenzpunkte

## Marker und Kamera prüfen

Erzeuge einen Marker gemäß der ArUco-Anleitung. Miss seine schwarze Außenkante, dokumentiere Dictionary und ID und befestige ihn plan am Mobi. Prüfe zunächst die Erkennung mit einer Webcam, danach mit der Deckenkamera. Zugangsdaten nicht im Repository speichern.

## Kamerakalibrierung

Erfasse mehrere Bilder eines Kalibriermusters in unterschiedlichen Lagen. Ermittle Kameramatrix und Verzerrungskoeffizienten mit `cv2.calibrateCamera`. Verwende dieselbe Auflösung und Optik wie bei der späteren Messung. Prüfe den Reprojektionsfehler und speichere die Kalibrierdaten.

## Laborkoordinaten bestimmen

Definiere Ursprung, x- und y-Achse des Labors. Vermesse mindestens vier nicht kollineare, gut verteilte Referenzpunkte in der Ebene des Markers. Verwende zusätzliche unabhängige Kontrollpunkte. Entzerre die Bildpunkte mit `cv2.undistortPoints` (mit `P=K` für Pixelkoordinaten). Bestimme eine Homographie mit `cv2.findHomography` von den entzerrten Pixelkoordinaten zu metrischen Laborkoordinaten.

Transformiere alle vier Markerecken mit `cv2.perspectiveTransform`. Der Mittelpunkt ergibt sich aus den transformierten Ecken, die Orientierung aus einer definierten Markerkante:

```python
import numpy as np

# points_lab: vier transformierte Markerecken in Metern
center = np.mean(points_lab, axis=0)
edge = points_lab[1] - points_lab[0]
yaw = np.arctan2(edge[1], edge[0])
```

Berücksichtige den festen Winkel und Positionsversatz zwischen Marker und Robotermitte. Eine Homographie gilt nur für die kalibrierte Ebene. Bei wechselnder Markerhöhe ist eine räumliche Pose mit `solvePnP` und einer vermessenen Kamera-Labor-Transformation erforderlich.

## ROS2-Anbindung als Erweiterung

Veröffentliche die berechnete Pose in einer eigenen Node als `geometry_msgs/msg/PoseStamped`, beispielsweise auf `/aruco/pose`. Verwende einen definierten Labor-Frame, metrische Position, Quaternion und einen zur Aufnahme passenden Zeitstempel. Bei fehlender Erkennung keine alte Pose als neue Messung ausgeben. Die Python-Umgebung muss mit ROS2 kompatibel sein; alternativ Bildauswertung und ROS2-Publisher trennen.

```bash
ros2 topic info /aruco/pose -v
ros2 topic echo /aruco/pose --once
```

Das Topic ist ein Vorschlag und entsteht erst durch die eigene Implementierung.

## Funktionstest und Auswertung

Prüfe mindestens fünf unabhängige Positionen und mehrere Orientierungen bei stehendem Mobi. Vergleiche Soll- und Istwerte in Metern und Grad. Berechne den mittleren quadratischen Positionsfehler (RMSE) und die maximale Abweichung. Untersuche Randbereiche, Beleuchtung und Verdeckungen. Vergleiche anschließend mit Odometrie oder SLAM nur nach Transformation in ein gemeinsames Koordinatensystem und zeitlicher Zuordnung.

## Abgabe

Python-Code, Kalibrierdaten, Skizze des Labor-Frames, Messwerttabelle und Fehlerauswertung. Dokumentiere Markergröße, Kameraauflösung und Grenzen der Methode. Eine vollständige Musterlösung wird nicht vorgegeben.

## Erwartetes Ergebnis

Ein Programm liefert metrische Position und Orientierung mit dokumentierten Messabweichungen.

## Nächster Schritt

[T13 – Mobi im virtuellen Robotiklabor]({{ '/tutorials/mobi_im_robotiklabor.html' | relative_url }})
