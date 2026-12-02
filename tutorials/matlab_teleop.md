---
layout: default
title: T20 – Tastatursteuerung mit MATLAB
parent: Tutorials
nav_order: 20
---

# T20 – Tastatursteuerung mit MATLAB

**Themenbereich:** MATLAB und ROS2

[PDF herunterladen]({{ '/assets/pdf/tutorials/T20.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Entwickle eine MATLAB-Tastatursteuerung mit sicherer Fahrfreigabe. Eine eigene MATLAB-Anwendung entwickeln, die den realen Mobi über Tastatureingaben steuert. Die Anwendung soll Geschwindigkeiten begrenzen und bei ausbleibender Bedienung sicher anhalten.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Callbacks und Timer nutzen.
- Einheiten umrechnen.
- Stopp und Ausfall prüfen.

## Voraussetzungen

- [MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }}) und ROS Toolbox.
- [T18 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}) und [T19 – Mobi mit MATLAB]({{ '/tutorials/mobi_matlab.html' | relative_url }}).
- Erfolgreicher [Funktionstest am realen Mobi]({{ '/tutorials/funktionstest_mobi.html' | relative_url }}).
- Geprüfte Einheitenumrechnung aus [T5 – Tastatursteuerung mit Teleop]({{ '/tutorials/teleop_keyboard.html' | relative_url }}).

## Verbindung herstellen

Verbinde den MATLAB-PC mit dem Labornetz. Verwende mobi-sigma als Beispiel und die für dieses Gerät geprüfte Domain und Discovery-Konfiguration. Andere Mobis dürfen keine Fahrbefehle aus dieser Übung empfangen. Prüfe die Zuordnung der Topics und stelle sicher, dass keine andere Steuerung aktiv ist.

Auf dem Ubuntu-PC:

```bash
ros2 topic list -t
ros2 topic info /cmd_vel -v
```

## Publisher vorbereiten

Zunächst ausschließlich auf einem Testtopic ohne Verbindung zur Fahrsteuerung arbeiten. Domain 0 ist das dokumentierte Laborbeispiel und bei Bedarf zu ersetzen.

```matlab
node = ros2node('/matlab_teleop',0);
pub = ros2publisher(node,'/matlab_test/twist','geometry_msgs/Twist');
cmd = ros2message(pub);
cmd.linear.x = 0;
cmd.linear.y = 0;
cmd.angular.z = 0;
send(pub,cmd);
```

Auf dem Ubuntu-PC prüfen:

```bash
ros2 topic echo /matlab_test/twist
```

**Erwartet** Eine Twist-Nachricht mit Nullgeschwindigkeiten wird angezeigt. Es erfolgt keine Bewegung.

## Tastatursteuerung entwickeln

Erstelle ein MATLAB-Fenster mit `figure` und den Callbacks `WindowKeyPressFcn` und `WindowKeyReleaseFcn`. Verwende beispielsweise folgende Tasten:

| Taste | Funktion |
|---|---|
| W | Vorwärts |
| S | Rückwärts |
| A | Linksdrehung |
| D | Rechtsdrehung |
| Leertaste | Stopp |
| Esc | Steuerung beenden |

Entwickle die Zuordnung zu `linear.x` und `angular.z` selbst. Für holonome Fahrwerke kann die Querbewegung über `linear.y` als Erweiterung ergänzt werden, sofern die Firmware diese unterstützt.

Verwende einen periodischen Timer zum Senden der Befehle. Begrenze die Geschwindigkeiten und implementiere eine zeitlich begrenzte Fahrfreigabe, die ohne erneute gültige Bedienung abläuft. Verlasse dich nicht allein auf das KeyRelease-Ereignis: Bei Fokusverlust können Ereignisse fehlen. Falls eine zuverlässige Fokusprüfung nicht möglich ist, muss die zeitlich begrenzte Freigabe den Stopp sicherstellen. Bei Stopp, Fensterende und Fehlern Nullbefehle senden und den Timer beenden. Ein roboterseitiger, unabhängig geprüfter Watchdog muss auch bei Netzwerkverlust oder MATLAB-Absturz anhalten.

## Einheiten und Funktionstest

MATLAB verwendet in dieser Übung SI-Einheiten (m/s und rad/s). Die dokumentierte Mobi-Firmware erwartet mm/s und mrad/s. Implementiere und überprüfe die erforderliche Umrechnung selbst. Bei Verwendung der vorhandenen Umrechnungsnode darf nicht nochmals umgerechnet werden.

Prüfe auf dem Testtopic Vorzeichen, Grenzwerte, Tastenwechsel, Loslassen, Fokusverlust, Zeitüberschreitung und Programmende. Überprüfe auch, dass keine Verbindung vom Testtopic zur realen Fahrsteuerung besteht.

## Fahrtest am realen Mobi

Erst nach erfolgreichem Test der gesamten Steuerkette, bestätigtem Watchdog und Freigabe durch die Laborbetreuung darf die MATLAB-Anwendung mit der realen Fahrsteuerung verbunden werden. Verwende bei vorhandener Umrechnungsnode deren Eingang `/teleop_raw` statt direkt `/cmd_vel`. Prüfe die tatsächlichen Topic-Namen und die Einheiten am Ausgang der Umrechnungsnode.

Freien Fahrbereich, geringe Geschwindigkeit, Aufsicht und eine unabhängige erreichbare Stoppmöglichkeit sicherstellen. Teste zunächst eine kurze Bewegung und anschließend den Stopp. Bei unerwartetem Verhalten sofort abbrechen. Bei fehlendem oder ungeprüftem Watchdog bleibt die Übung auf das Testtopic beschränkt.

## Abgabe

MATLAB-Skript, Tastenbelegung, dokumentierte Einheitenumrechnung, Geschwindigkeitsgrenzen und Testprotokoll einschließlich Stopp- und Ausfalltests. Die vollständige Implementierung ist eine studentische Aufgabe.

<a href="https://www.mathworks.com/help/ros/" target="_blank" rel="noopener noreferrer">MathWorks ROS Toolbox</a> · <a href="https://www.mathworks.com/help/matlab/ref/matlab.ui.figure-properties.html" target="_blank" rel="noopener noreferrer">MATLAB-Fenstereigenschaften</a>

## Erwartetes Ergebnis

Ein Skript und Testprotokoll liegen vor; reale Fahrt erst nach bestätigtem Watchdog und Freigabe.

## Nächster Schritt

[T21 – Offline-LiDAR-SLAM mit MATLAB]({{ '/tutorials/lidar/offline_lidar_slam_matlab.html' | relative_url }})
