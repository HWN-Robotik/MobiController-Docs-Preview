---
layout: default
title: Erster Test mit Teleop Keyboard
parent: Erste Schritte
nav_order: 7
---

# Erster Test mit Teleop Keyboard

## Aufgabe zur Einheitenumrechnung

`teleop_twist_keyboard` sendet `geometry_msgs/Twist` üblicherweise in `m/s` und `rad/s`. Die Firmware-Dokumentation nennt `mm/s` und `mrad/s`. Entwickle die erforderliche Umrechnung selbst.

1. Umrechnung implementieren.
2. Werte und Stoppbefehl zunächst ohne reale Roboterbewegung prüfen.
3. Erst nach erfolgreicher Prüfung der gesamten Steuerkette den realen Fahrtest durchführen.

## Fahrtest mit Teleop Keyboard

Die geprüfte Umrechnungsnode muss `/teleop_raw` empfangen und die firmwaregerechten Befehle veröffentlichen. Freien Fahrbereich, Aufsicht und erreichbare Stoppmöglichkeit sicherstellen. Nach erfolgreicher Prüfung der Umrechnung auf `mobi-sigma` in einem SSH-Terminal starten.

```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/teleop_raw
```

1. Tastenbelegung und Stoppfunktion in der Terminalausgabe prüfen.
2. Mit geringer Geschwindigkeit einen kurzen Fahrbefehl ausführen.
3. Anhalten und Stillstand kontrollieren.
4. Teleop mit `Ctrl+C` beenden.

**Erwartet** Der Roboter reagiert kontrolliert und hält zuverlässig an.

Siehe [Teleop Keyboard]({{ '/tutorials/teleop_keyboard.html' | relative_url }}). 

## Nächster Schritt

[Fehlersuche]({{ '/setup/fehlersuche.html' | relative_url }})
