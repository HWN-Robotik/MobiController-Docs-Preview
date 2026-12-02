---
layout: default
title: T8 – USB-Webcam einrichten
parent: Tutorials
nav_order: 8
---

# T8 – USB-Webcam einrichten
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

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

## Nächster Schritt

[T9 – Steuerung mit Gamepad]({{ '/tutorials/gamepad/gamepad.html' | relative_url }})
