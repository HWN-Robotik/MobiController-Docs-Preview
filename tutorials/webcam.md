---
layout: default
title: T9 – USB-Webcam einrichten
parent: Tutorials
nav_order: 9
---

# T9 – USB-Webcam einrichten

**Themenbereich:** Sensorik
{: .no_toc }

[PDF herunterladen]({{ '/assets/pdf/tutorials/T09.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Binde eine USB-Webcam für spätere Bildverarbeitung über ROS2 ein.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Kameragerät identifizieren.
- Treiber starten.
- Bildtopic prüfen.

## V4L2 Camera installieren

Paketlisten aktualisieren:

```bash
sudo apt update
```

ROS-2-Paket installieren:

```bash
sudo apt install ros-jazzy-v4l2-camera
```

## Kamera starten

Auf dem Rechner mit angeschlossener Kamera `ls /dev/video*` ausführen. ROS2 Jazzy aktivieren.

```bash
ros2 run v4l2_camera v4l2_camera_node
```

## Funktionsprüfung

`ros2 topic list -t` ausführen und das Bildtopic in RViz2 als Image anzeigen. Gerätepfad und Zugriffsrechte bei Fehlern prüfen.

## Erwartetes Ergebnis

Kamerabilder sind über ein ROS2-Bildtopic sichtbar.

## Nächster Schritt

[T10 – Kinematik und Radodometrie]({{ '/tutorials/radodometrie.html' | relative_url }})
