---
layout: default
title: T4 – Funktionstest am realen Mobi
parent: Tutorials
nav_order: 4
---

# T4 – Funktionstest am realen Mobi

**Themenbereich:** Inbetriebnahme und manuelle Steuerung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T04.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Prüfe die Grundfunktionen von mobi-sigma ohne Fahrbewegung. Prüfe die wichtigsten ROS2-Funktionen von `mobi-sigma` ohne Fahrbewegung. Die Befehle gelten für den Entwicklungs-PC `roblab01` und den Roboter `mobi-sigma`.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- SSH und Agent prüfen.
- Sensorwerte auslesen.
- Fehler dokumentieren.

## Voraussetzungen

- Mobi sicher abgestellt und eingeschaltet; keine Fahrbefehle senden.
- ROS2 Jazzy, SSH und Static Peers sind gemäß [Erste Schritte]({{ '/setup/setup.html' | relative_url }}) eingerichtet.
- `roblab01` hat die IP-Adresse `10.94.160.105`, `mobi-sigma` die Adresse `10.94.160.56`. Bei anderen Geräten Werte anpassen.

## 1. Verbindung zum Mobi prüfen

Auf `roblab01`:

```bash
ssh mobi-sigma
```

**Erwartet** Eine Shell auf `mobi-sigma`. Bei Problemen die [SSH-Anleitung]({{ '/setup/ssh_einrichten.html' | relative_url }}) prüfen.

## 2. micro-ROS Agent prüfen

Auf `mobi-sigma`:

```bash
pgrep -af micro_ros_agent
```

**Erwartet** Ein laufender Agent-Prozess. Läuft keiner, den Agenten nach der [Anleitung zur ROS2-Kommunikation]({{ '/setup/kommunikation_pruefen.html' | relative_url }}) prüfen. Den Agenten nicht parallel mehrfach starten.

Danach die SSH-Sitzung beenden:

```bash
exit
```

## 3. ROS2-Topics prüfen

Auf `roblab01`:

```bash
source ~/.bashrc
ros2 topic list
```

**Erwartet** Unter anderem `/battery_state`, `/imu`, `/ultra_ranges` und `/encoders`, sofern die entsprechenden Nodes laufen. Wenn die Liste unvollständig ist, Static Peers und Agent prüfen.

Nach Bedarf für jedes Topic den Nachrichtentyp anzeigen:

```bash
ros2 topic type /battery_state
ros2 topic type /imu
ros2 topic type /ultra_ranges
ros2 topic type /encoders
```

## 4. Akkustatus prüfen

Auf `roblab01`:

```bash
ros2 topic echo /battery_state --once
```

**Erwartet** Eine Nachricht mit Batteriedaten. Vorhandene Felder und Werte dokumentieren. Eine Bewertung des Ladezustands setzt die tatsächlich verwendete Nachricht und deren Felder voraus.

## 5. IMU prüfen

```bash
ros2 topic echo /imu --once
```

**Erwartet** Eine IMU-Nachricht mit Messwerten. Nur bei sicher abgestelltem Roboter eine vorsichtige Lageänderung vornehmen und prüfen, ob sich passende Messwerte ändern. Den Roboter nicht kippen, wenn dadurch Komponenten beschädigt werden könnten.

## 6. Ultraschallsensoren prüfen

```bash
ros2 topic echo /ultra_ranges --once
```

**Erwartet** Messwerte der Ultraschallsensoren. Ein geeignetes Hindernis vor einen Sensor halten und den Wert erneut abfragen. Die Sensorzuordnung steht in der [ROS2-Schnittstellenbeschreibung]({{ '/firmware/interfaces.html' | relative_url }}), sofern dort dokumentiert.

## 7. Encoder prüfen

```bash
ros2 topic echo /encoders --once
```

**Erwartet** Eine Nachricht mit Encoderwerten. Ohne Bewegung können Werte konstant bleiben. Für einen dynamischen Test nur nach Freigabe und gemäß Laborregeln ein Rad vorsichtig von Hand bewegen; andernfalls die Encoderprüfung auf die erfolgreiche Nachrichtenausgabe beschränken.

## 8. Ergebnisse festhalten

| Prüfung | Ergebnis |
|---|---|
| SSH-Verbindung | OK / Fehler |
| micro-ROS Agent | OK / Fehler |
| ROS2-Topics | OK / Fehler |
| Akkustatus | OK / Fehler |
| IMU | OK / Fehler |
| Ultraschall | OK / Fehler |
| Encoder | OK / Fehler |

Bei einem Fehler den ausgeführten Befehl und die Terminalausgabe dokumentieren. Ein fehlendes Topic kann auch bedeuten, dass der zugehörige Treiber nicht gestartet ist.

## Erwartetes Ergebnis

Ein Protokoll enthält Akku-, IMU-, Ultraschall- und Encoderwerte sowie den Status der Schnittstellen.

## Nächster Schritt

[T5 – Tastatursteuerung mit Teleop]({{ '/tutorials/teleop_keyboard.html' | relative_url }})
