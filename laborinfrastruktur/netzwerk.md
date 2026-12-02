---
layout: default
title: Netzwerk
parent: Infrastruktur
nav_order: 1
---

# Netzwerk

Die folgenden Adressen sind für das Robotiklabor dokumentiert. Bei anderen Geräten die Adressen entsprechend anpassen.

## Anmeldung im WLAN Labor Robotik

Für die ROS2-Kommunikation im Robotiklabor müssen sich alle ROS-Teilnehmer im selben Netz befinden. Der Ubuntu-PC und der Mobi befinden sich im Subnetz **Labor Robotik**.

Bei Verwendung eines eigenen Laptops muss dieser ebenfalls mit dem WLAN **Labor Robotik** verbunden werden. Die Zugangsdaten und Anmeldung bei der Laborbetreuung erfragen.

## Geräteübersicht

| Gerät | IP-Adresse | Funktion |
|---|---|---|
| `roblab01` | `10.94.160.105` | Entwicklungs-PC |
| `mobi-sigma` | `10.94.160.56` | Mobiler Roboter |
| Deckenkamera | `10.94.160.3` | Bildübertragung |
| Referenten-PC | `10.94.160.107` | Pozyx-Controller und MQTT |

## Verbindung prüfen

Auf dem Ubuntu-PC im Labornetz ausführen.

```bash
hostname -I
ip route
ping -c 3 10.94.160.56
```

**Erwartet** Der Mobi antwortet. Ein fehlender Ping allein beweist keine unterbrochene Verbindung.

```bash
ssh mobi-sigma
```

**Erwartet** Anmeldung am Mobi. Bei fehlender SSH-Konfiguration siehe [SSH-Verbindung einrichten]({{ '/setup/ssh_einrichten.html' | relative_url }}).

## ROS2-Kommunikation

Die Konfiguration und Prüfung sind unter [Static Peers einrichten]({{ '/setup/static_peers_einrichten.html' | relative_url }}) und [ROS2-Kommunikation prüfen]({{ '/setup/kommunikation_pruefen.html' | relative_url }}) beschrieben.

## Fehlersuche

- Verbindung zum Labornetz prüfen.
- IP-Adressen und Hostnamen kontrollieren.
- Bei fehlendem Zugriff die Laborbetreuung kontaktieren.

## Nächster Schritt

[Deckenkamera]({{ '/laborinfrastruktur/deckenkamera.html' | relative_url }})
