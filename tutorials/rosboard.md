---
layout: default
title: T3 – ROSboard – ROS2-Daten im Browser
parent: Tutorials
nav_order: 3
---

# T3 – ROSboard – ROS2-Daten im Browser

**Themenbereich:** ROS2-Grundlagen und Visualisierung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T03.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Richte ROSboard ein und beobachte ROS2-Daten im Browser. Mit ROSboard ausgewählte ROS2-Topics im Webbrowser beobachten. Anders als RViz2 benötigt die Anzeige auf dem Client keine RViz2-Installation.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Webserver starten.
- Topics auswählen.
- Netzwerkzugriff prüfen.

## Voraussetzungen

- Ubuntu 24.04, ROS2 Jazzy und ein eingerichteter ROS2-Workspace.
- ROS2-Topics sind lokal oder über die eingerichteten Static Peers sichtbar.
- Installation und Betrieb erfolgen zunächst **auf dem Entwicklungs-PC**. Der Webserver soll nur in einem vertrauenswürdigen Labornetz erreichbar sein.

## 1. ROSboard installieren

Das Open-Source-Paket stammt aus dem externen Repository <a href="https://github.com/dheera/rosboard" target="_blank" rel="noopener noreferrer">dheera/rosboard</a>. Die folgenden Schritte sind für ROS2 Jazzy vorgesehen, aber noch nicht im Labor getestet.

```bash
sudo apt update
sudo apt install python3-tornado python3-psutil python3-pil
cd ~/ros2_ws/src
git clone https://github.com/dheera/rosboard.git
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install --packages-select rosboard
source ~/ros2_ws/install/setup.bash
```

**Hinweis** Das Projekt nennt zusätzlich `simplejpeg` als optionale Abhängigkeit. Bei fehlenden Python-Modulen die Fehlermeldung prüfen und die Abhängigkeiten gemäß Repository installieren. Keine systemweite `pip`-Installation mit `sudo pip` erzwingen.

## 2. ROS2-Daten prüfen

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic list
```

Für einen Test ohne Mobi kann in einem zweiten Terminal ein ROS2-Demo-Talker gestartet werden:

```bash
ros2 run demo_nodes_cpp talker
```

**Erwartet** Mindestens ein Topic mit laufenden Nachrichten, beispielsweise `/chatter`.

## 3. ROSboard starten

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run rosboard rosboard_node
```

Auf demselben PC im Browser öffnen:

```text
http://localhost:8888/
```

**Erwartet** Die ROSboard-Oberfläche öffnet sich. Wähle ein verfügbares Topic und beobachte die Daten.

## 4. Daten von mobi-sigma anzeigen

Auf `roblab01` die ROS2-Verbindung zu `mobi-sigma` nach [Erste Schritte]({{ '/setup/setup.html' | relative_url }}) prüfen:

```bash
ros2 topic list
```

Sind `/battery_state`, `/imu`, `/ultra_ranges` und `/encoders` sichtbar, können diese Topics in ROSboard ausgewählt werden. Die Darstellung hängt vom Nachrichtentyp und den verfügbaren ROSboard-Viewern ab.

**Aufgabe** Vergleiche die Darstellung eines Topics in ROSboard mit der Ausgabe von `ros2 topic echo`.

## 5. Zugriff von einem anderen Gerät

Wenn ROSboard auf `roblab01` läuft, kann die Oberfläche im Labornetz gegebenenfalls über `http://10.94.160.105:8888/` erreicht werden. Voraussetzung sind eine passende Server-Bind-Adresse und Firewallfreigabe.

**Sicherheit** ROSboard bietet in der hier beschriebenen Grundkonfiguration keine Benutzeranmeldung. Port `8888` nicht öffentlich ins Internet freigeben. Für einen sicheren Fernzugriff stattdessen beispielsweise einen SSH-Tunnel verwenden.

## Fehlersuche

| Problem | Prüfung |
|---|---|
| `Package 'rosboard' not found` | Workspace erneut sourcen und Build-Ausgabe prüfen |
| Python-Modul fehlt | Abhängigkeiten laut Fehlermeldung installieren |
| Browser nicht erreichbar | Laufenden Prozess, Port `8888` und Firewall prüfen |
| Keine Topics | `ros2 topic list`, ROS-Domain und Static Peers prüfen |
| Topic ohne passende Ansicht | Nachrichtentyp und ROSboard-Viewer prüfen |

## Erwartetes Ergebnis

Laufende Testnachrichten und bei verfügbarer Laborverbindung Mobi-Sensordaten sind sichtbar.

## Nächster Schritt

[T4 – Funktionstest am realen Mobi]({{ '/tutorials/funktionstest_mobi.html' | relative_url }})
