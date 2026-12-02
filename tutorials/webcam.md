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
# USB Webcam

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

```bash
ros2 run v4l2_camera v4l2_camera_node
```

## Nächster Schritt

[T9 – Steuerung mit Gamepad]({{ '/tutorials/gamepad/gamepad.html' | relative_url }})
