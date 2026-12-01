---
layout: default
title: Simulationsmodell und Grenzen
parent: Mobi – virtuell
nav_order: 4
---

# Simulationsmodell und Grenzen

## Aufbau

Das Paket `mobi_sim_ultrasonic` enthält das Robotermodell, Gazebo-Startdateien, eine RViz2-Konfiguration und einen Konverter für Ultraschallmessungen.

| Verzeichnis | Inhalt |
| --- | --- |
| `urdf/` | Robotermodell und Gazebo-Erweiterungen als Xacro |
| `launch/` | Gazebo-Startdatei |
| `worlds/` | Einfache Simulationswelt `empty.sdf` |
| `scripts/` | Ultraschall-Konverter |
| `rviz/` | RViz2-Konfiguration |

## Modell und Einschränkungen

- Vier Räder mit Differentialantrieb, LiDAR, IMU und Odometrie sind modelliert.
- Ultraschallmessungen sind idealisiert und enthalten derzeit kein zusätzliches Messrauschen.
- Die RViz2-Konfiguration zeigt die Sensoren relativ zu `base_link`.
- Die dynamische TF-Kette ist vor Navigationsaufgaben gesondert zu prüfen. Laut Repository wurde eine Gazebo-Modell-TF-Bridge zur Vermeidung möglicher Konflikte deaktiviert.
- Die Simulation ersetzt keine Prüfung des Fahrverhaltens am realen Mobi.

## Quellcode

<a href="https://github.com/HWN-Robotik/mobi_sim_ultrasonic" target="_blank" rel="noopener noreferrer">Simulationsrepository auf GitHub</a>

## Nächster Schritt

[Tutorials & Übungen]({{ '/tutorials/tutorials.html' | relative_url }})
