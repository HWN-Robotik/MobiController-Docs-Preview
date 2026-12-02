---
layout: default
title: Pozyx
parent: Infrastruktur
nav_order: 5
---

# Pozyx

> **Aktuell nicht verfügbar** Das System Pozyx wurde vom Hersteller abgekündigt und steht daher aktuell nicht zur Verfügung. Die folgenden Anleitungen bleiben als Referenz erhalten.

Pozyx dient zur Positionsbestimmung im Robotiklabor. Verwendet wird die Creator-Produktlinie.

[Pozyx Creator – Dokumentation](https://docs.pozyx.io/creator/getting-started){:target="_blank" rel="noopener noreferrer"}

## Referenzstationen (Anchors)

Fünf fest montierte Anchors bilden das vermessene Referenzsystem. Vor der Verwendung alle Anchors mit Strom versorgen. Ihre hinterlegten Positionen nicht verändern.

## Mobile Sender (Tags)

![Pozyx-Tag]({{ '/assets/imgs/robotiklabor/pozyx_tag.jpg' | relative_url }})

In jedem Mobi ist laut Labordokumentation ein Tag eingebaut. Tags benötigen USB zur Stromversorgung. Ein Tag muss zusätzlich per USB mit dem Referenten-PC verbunden sein.

## System starten

1. Anchors mit Strom versorgen.
2. Einen Tag per USB mit dem Referenten-PC verbinden.
3. Pozyx Creator Controller auf dem Referenten-PC starten.
4. Den Tag des Mobi mit Strom versorgen.

## Positionen visualisieren

[Pozyx-Webinterface öffnen](https://app.pozyx.io){:target="_blank" rel="noopener noreferrer"}

Mit den in der Lehrveranstaltung bereitgestellten Zugangsdaten anmelden.

![Pozyx-Visualisierung]({{ '/assets/imgs/robotiklabor/pozyx_visualisierung.png' | relative_url }})

Fehlende Anchors oder Tags über **Discover devices** suchen.

## Positionsdaten über MQTT

Die Creator-Controller-Applikation veröffentlicht laut Labordokumentation die Positionsdaten aktiver Tags über MQTT. Mit [MQTT Explorer](https://mqtt-explorer.com/){:target="_blank" rel="noopener noreferrer"} verbinden.

| Einstellung | Wert |
|---|---|
| Protokoll | `mqtt://` |
| Host | `10.94.160.107` |
| Port | `1883` |
| Benutzername und Passwort | Leer (dokumentierte Laborkonfiguration) |

Nur im vorgesehenen Labornetz verwenden. Die Daten können auch mit [MATLAB mqttclient](https://de.mathworks.com/help/icomm/ug/icomm.mqtt.client.html){:target="_blank" rel="noopener noreferrer"} oder [ROS2 mqtt_client](https://github.com/ika-rwth-aachen/mqtt_client){:target="_blank" rel="noopener noreferrer"} verarbeitet werden. MQTT-Topic und Nachrichtenformat im Explorer prüfen.

## Positionsdaten über ROS2

Die [ROS2-Schnittstellen]({{ '/firmware/interfaces.html' | relative_url }}) dokumentieren `/pozyx` als `geometry_msgs/msg/PoseStamped`. Bei laufendem Mobi und eingerichteter ROS2-Kommunikation auf dem Entwicklungs-PC prüfen.

```bash
ros2 topic info /pozyx
ros2 topic echo /pozyx --once
```

**Erwartet** Eine Positionsnachricht, sofern die Positionsbestimmung aktiv ist. MQTT und das ROS2-Topic sind getrennte Zugänge; eine automatische MQTT-ROS2-Weiterleitung ist nicht bestätigt.

## Funktionstest

- Fünf Anchors und den gewünschten Tag in der Visualisierung prüfen.
- Aktualisierung der Position bei sicherer manueller Bewegung eines Tags beobachten.
- MQTT-Nachrichten und gegebenenfalls ROS2-Positionsdaten prüfen.
- Bei fehlenden Daten Stromversorgung, USB-Verbindung und Creator Controller kontrollieren.

## Nächster Schritt

[Entwicklung]({{ '/entwicklung/entwicklung.html' | relative_url }})
