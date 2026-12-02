---
layout: default
title: T16 – SLAM mit realem Mobi
parent: Tutorials
nav_order: 16
---

# T16 – SLAM mit realem Mobi

**Themenbereich:** Simulation, Kartierung und SLAM

[PDF herunterladen]({{ '/assets/pdf/tutorials/T16.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Übertrage die SLAM-Konfiguration auf den realen Mobi.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Reale Schnittstellen prüfen.
- TF validieren.
- Parameter anpassen.

## Voraussetzungen

Der [Funktionstest am realen Mobi]({{ '/tutorials/funktionstest_mobi.html' | relative_url }}) muss erfolgreich sein. LiDAR-Treiber, metrische Odometrie und eine vollständige TF-Kette sind erforderlich. Die Umrechnung der Fahrbefehle ist vor Bewegungsversuchen zu implementieren und zu prüfen.

## Schnittstellen prüfen

Auf `roblab01` mit der für `mobi-sigma` eingerichteten ROS-Domain und Static Peers:

```bash
ros2 topic list
ros2 topic info /scan -v
ros2 topic echo /scan --once --qos-reliability best_effort
ros2 topic info /odom -v
ros2 run tf2_ros tf2_echo odom base_link
```

Prüfe zusätzlich die Transformation von `base_link` zum tatsächlichen LiDAR-Frame aus dem Scan-Header. Fehlende Odometrie muss aus den realen Encoderdaten und der Robotergeometrie bereitgestellt werden.

## Kartierung vorbereiten

Übernimm die Simulationskonfiguration in eine separate YAML-Datei. Setze `use_sim_time: false`, die tatsächlich verwendeten Frame- und Topic-Namen sowie die bestätigte LiDAR-Reichweite. Starte SLAM erst nach erfolgreicher Prüfung aller Voraussetzungen.

**Noch zu prüfen** Die vollständige Odometrie- und TF-Anbindung des realen Mobi ist nicht bestätigt. Kein Fahrtest ohne geprüfte Steuerung, freien Fahrbereich und sichere Stoppmöglichkeit.

## Erwartetes Ergebnis

Eine reale SLAM-Konfiguration und ein Prüfprotokoll liegen vor; Fahrt nur bei erfüllten Voraussetzungen.

## Nächster Schritt

[T17 – Autonome Navigation mit Nav2]({{ '/tutorials/nav2.html' | relative_url }})
