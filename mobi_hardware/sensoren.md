---
layout: default
title: "c) Sensoren"
parent: Hardware
grand_parent: Mobi – real
nav_order: 3
---

# c) Sensoren

## Encoder

Die Encoder erfassen die Radbewegung. Die dokumentierten Kennwerte stehen unter [Getriebemotor]({{ '/mobi_hardware/aktoren.html#getriebemotor' | relative_url }}). Die genaue Impulsauswertung ist noch zu prüfen.

## IMU

**Komponente** BNO055. Erfasst inertiale Messgrößen. Anbindung und Konfiguration sind noch nicht näher dokumentiert.

[Datenblatt BNO055](https://cdn-shop.adafruit.com/datasheets/BST_BNO055_DS000_12.pdf){:target="_blank" rel="noopener noreferrer"}

## Ultraschallsensoren

**Komponente** HC-SR04. Dient zur Abstandsmessung. Die konkrete Sensoranordnung ist noch nicht näher dokumentiert.

[Datenblatt HC-SR04](https://cdn.shopify.com/s/files/1/1509/1638/files/HC-SR04_Ultraschallmodule_Datenblatt.pdf?8650529508855745030){:target="_blank" rel="noopener noreferrer"}

## LiDAR

**Komponente** RPLIDAR A2M8. Liefert Laserscandaten.

[Herstellerinformationen](https://www.slamtec.com/en/Lidar/A2){:target="_blank" rel="noopener noreferrer"}

## 2D-Kamera

**Noch zu dokumentieren** Modell, Anschluss und ROS2-Schnittstelle.

## 3D-Kamera

**Komponente** Intel RealSense D435. Dient zur Tiefenbildaufnahme.

[Herstellerinformationen](https://www.intelrealsense.com/depth-camera-d435/){:target="_blank" rel="noopener noreferrer"}

## Nächster Schritt

[d) Akku]({{ '/mobi_hardware/akku.html' | relative_url }})
