---
layout: default
title: T7 – IMU kalibrieren
parent: Tutorials
nav_order: 7
---

# T7 – IMU kalibrieren

**Themenbereich:** Sensorik
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Einleitung

Die IMU muss kalibriert werden, um voll funktionsfähig zu sein.

## Kalibrierung

Auf dem Entwicklungs-PC nach erfolgreichem Funktionstest `ros2 service list -t` ausführen. Die dokumentierten Services und ihre Typen mit der aktuellen Firmware abgleichen. Kalibrierung nur bei gesichertem Roboter durchführen.

Eine Kalibrierungs-Anleitung kann auf [YouTube](https://www.youtube.com/watch?v=Bw0WuAyGsnY){:target="_blank" rel="noopener noreferrer"} gefunden werden.

Der Kalibrierungsstatus kann mit [/imu_get_calib_status]({{ '/firmware/interfaces.html' | relative_url }}#imu_get_calib_status) abgefragt werden.

## Speichern der Kalibrationsdaten

Die Kalibrationsdaten können mit den Services [/imu_get_calib_data]({{ '/firmware/interfaces.html' | relative_url }}#imu_get_calib_data) und [/imu_set_calib_data]({{ '/firmware/interfaces.html' | relative_url }}#imu_set_calib_data) abgerufen und wieder gesetzt werden.
Dies ermöglicht es, die Daten lokal abzuspeichern, damit die IMU nicht nach jedem neustart erneut kalibriert werden muss.

## Nächster Schritt

[T8 – LiDAR einrichten]({{ '/tutorials/lidar/lidar_package.html' | relative_url }})
