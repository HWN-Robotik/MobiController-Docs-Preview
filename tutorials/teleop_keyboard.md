---
layout: default
title: T5 – Tastatursteuerung mit Teleop
parent: Tutorials
nav_order: 5
---

# T5 – Tastatursteuerung mit Teleop

**Themenbereich:** Inbetriebnahme und manuelle Steuerung
{: .no_toc }

[PDF herunterladen]({{ '/assets/pdf/tutorials/T05.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Entwickle die Steuerkette für die Tastaturbedienung des Mobi einschließlich Einheitenumrechnung.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Twist interpretieren.
- Einheiten umrechnen.
- Stopp prüfen.

## Voraussetzungen

[Erste Schritte]({{ '/setup/setup.html' | relative_url }}) und [Funktionstest]({{ '/tutorials/funktionstest_mobi.html' | relative_url }}) abschließen. Beispielgerät `mobi-sigma`.

## Durchführung

Der micro-ROS Agent startet automatisch. Prüfe ihn gemäß [ROS2-Kommunikation prüfen]({{ '/setup/kommunikation_pruefen.html' | relative_url }}). Kein routinemäßiger RESET.

Auf dem Entwicklungs-PC:

```bash
sudo apt install ros-jazzy-teleop-twist-keyboard
source /opt/ros/jazzy/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/teleop_raw
```

In einem zweiten Terminal derselben ROS-Domain `ros2 topic echo /teleop_raw` ausführen. Die Werte beim Betätigen der Tasten und beim Stoppen prüfen. `/teleop_raw` darf nicht direkt mit der Motorsteuerung verbunden sein.

## Aufgabe

Entwickle die Einheitenumrechnung von m/s und rad/s in die laut Firmware erwarteten mm/s und mrad/s. Prüfe die gesamte Steuerkette ohne Bewegung. Erst nach erfolgreicher Prüfung und unter Aufsicht den [Fahrtest]({{ '/setup/teleop_test.html' | relative_url }}) durchführen.

## Erwartetes Ergebnis

Testnachrichten belegen die korrekte Umrechnung; reale Fahrt erst nach Freigabe.

## Nächster Schritt

[T6 – Steuerung mit Gamepad]({{ '/tutorials/gamepad/gamepad.html' | relative_url }})
