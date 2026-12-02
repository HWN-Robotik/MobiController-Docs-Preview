---
layout: default
title: MATLAB einrichten
parent: Entwicklungsumgebung
nav_order: 9
---

# MATLAB einrichten

Optionale Entwicklungsumgebung für ROS2-Kommunikation, Datenanalyse und Algorithmenentwicklung unter Windows 11 oder Ubuntu 24.04.

## Installation und Lizenz

Installiere MATLAB über das MathWorks-Konto mit der für dich verfügbaren Lizenz. Die Verfügbarkeit der Hochschullizenz bei der Laborbetreuung klären. Für ROS2 Jazzy empfiehlt MathWorks MATLAB ab R2025a.

| Produkt | Verwendung |
|---|---|
| MATLAB und ROS Toolbox | ROS2-Nodes, Topics und Nachrichten |
| Robotics System Toolbox | Robotermodelle und Kinematik, optional |
| Navigation Toolbox | SLAM und Navigation, optional |
| MATLAB Coder | Nur für entsprechende Codegenerierung und Deployment erforderlich |

Prüfe die versionsabhängigen Anforderungen an Python und Compiler in den offiziellen Systemanforderungen, insbesondere für benutzerdefinierte Nachrichten und Codegenerierung. Für den einfachen Topic-Test ist keine zusätzliche ROS2-Installation auf Windows erforderlich.

```matlab
version('-release')
ver
which ros2node
```

## Netzwerk und Discovery

Für reale Geräte muss der MATLAB-Rechner mit dem Labornetz verbunden sein. Verwende dieselbe Domain und kompatible DDS-Middleware wie der Mobi (im dokumentierten Beispiel Domain 0 und Fast DDS). Siehe [Netzwerk]({{ '/laborinfrastruktur/netzwerk.html' | relative_url }}) und [Static Peers]({{ '/setup/static_peers_einrichten.html' | relative_url }}).

Bei einem zusätzlichen Laptop muss dessen IP-Adresse bei der Discovery berücksichtigt werden. Die bestehende PC-Mobi-Verbindung nicht überschreiben. Prüfe in den ROS Toolbox-Einstellungen die Middleware und die für die MATLAB-Version unterstützte Discovery-Konfiguration. Die Wirkung von `ROS_STATIC_PEERS` in MATLAB nicht ungeprüft voraussetzen. Firewall-Regeln nur gezielt für das vertrauenswürdige Labornetz freigeben.

Für Simulation auf demselben Rechner verwende Domain 42 und lokale Discovery wie in den Simulationstutorials. Bei Windows und einem separaten Ubuntu-Rechner oder WSL ist LOCALHOST allein nicht ausreichend; eine getrennte Testumgebung und passende Discovery sind erforderlich. Keine realen Roboter in die Simulationsdomain aufnehmen.

## Funktionstest

Führe zunächst den Nachrichtenaustausch ohne Roboter aus, siehe [T18 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}).

## Referenzen

<a href="https://www.mathworks.com/help/ros/gs/ros-system-requirements.html" target="_blank" rel="noopener noreferrer">Systemanforderungen und ROS2-Versionen</a> · <a href="https://www.mathworks.com/help/ros/" target="_blank" rel="noopener noreferrer">ROS Toolbox</a>

## Nächster Schritt

[Erste Schritte]({{ '/setup/setup.html' | relative_url }})
