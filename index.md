---
title: Startseite
layout: home
nav_order: 1
---

# MobiController Docs

Willkommen bei der Dokumentation des mobilen Roboters **Mobi** im Studiengang **Robotik & KI** der HWN.

Hier findest du sowohl **Schritt-für-Schritt-Anleitungen** für die Arbeit mit Mobi als auch die **technische Dokumentation** zum Nachschlagen. Die Inhalte werden fortlaufend geprüft und ergänzt.

![Mobiler Roboter Mobi]({{ '/assets/imgs/mobi/mobi_neu.jpg' | relative_url }})

## Wo möchtest du beginnen?

### Ich bin neu bei Mobi

Richte zuerst die [Entwicklungsumgebung]({{ '/ros2/ros2.html' | relative_url }}) ein. Danach führen dich die [Ersten Schritte]({{ '/setup/setup.html' | relative_url }}) zur Inbetriebnahme. Mit den [Tutorials]({{ '/tutorials/tutorials.html' | relative_url }}) kannst du weiterarbeiten.

**Empfohlener Ablauf**

<div style="display: grid; grid-template-columns: minmax(0, 190px) minmax(0, 1fr); column-gap: 1rem; row-gap: 0.65rem; align-items: start; margin: 1rem 0 1.5rem;">
  <div><strong>1. Orientieren</strong></div>
  <div>Lies diese Übersicht und lerne die vorhandenen Dokumentationsbereiche kennen.</div>
  <div><strong>2. Vorbereiten</strong></div>
  <div>Richte <a href="{{ '/ros2/ros2.html' | relative_url }}">Entwicklungsumgebung</a> ein.</div>
  <div><strong>3. Verstehen</strong></div>
  <div>Nimm den Roboter mit <a href="{{ '/setup/setup.html' | relative_url }}">Erste Schritte</a> in Betrieb.</div>
  <div><strong>4. Ausprobieren</strong></div>
  <div>Arbeite die vorhandenen <a href="{{ '/tutorials/tutorials.html' | relative_url }}">Tutorials</a> durch.</div>
  <div><strong>5. Vertiefen</strong></div>
  <div>Nutze die technische Dokumentation für eigene Aufgaben und Projekte.</div>
</div>

> **Hinweis** Technische Voraussetzungen und Sicherheitsregeln stehen bei den jeweiligen Anleitungen.

### Ich suche technische Informationen

<div style="display: grid; grid-template-columns: minmax(0, 190px) minmax(0, 1fr); column-gap: 1rem; row-gap: 0.65rem; align-items: start; margin: 1rem 0 1.5rem;">
  <div><strong><a href="{{ '/ros2/ros2.html' | relative_url }}">Entwicklungsumgebung</a></strong></div>
  <div>Ubuntu 24.04, ROS2, Workspace und Visual Studio Code.</div>
  <div><strong><a href="{{ '/mobi_real/mobi_real.html' | relative_url }}">Mobi – real</a></strong></div>
  <div>Hardware und ROS2-Schnittstellen des realen Roboters.</div>
  <div><strong><a href="{{ '/mobi_virtuell/mobi_virtuell.html' | relative_url }}">Mobi – virtuell</a></strong></div>
  <div>Gazebo-Simulation, RViz2-Darstellung, Sensoren und ROS2-Topics.</div>
  <div><strong><a href="{{ '/slam/slam.html' | relative_url }}">SLAM &amp; Navigation</a></strong></div>
  <div>Kartierung, Koordinatensysteme, Lokalisierung und autonome Navigation.</div>
  <div><strong><a href="{{ '/laborinfrastruktur/laborinfrastruktur.html' | relative_url }}">Infrastruktur</a></strong></div>
  <div>Informationen zu Deckenkamera, Pozyx und Laborumgebung.</div>
</div>

### Ich möchte Mobi weiterentwickeln

<div style="display: grid; grid-template-columns: minmax(0, 190px) minmax(0, 1fr); column-gap: 1rem; row-gap: 0.65rem; align-items: start; margin: 1rem 0 1.5rem;">
  <div><strong><a href="{{ '/entwicklung/entwicklung.html' | relative_url }}">Entwicklung</a></strong></div>
  <div>Firmware, Weiterentwicklung, Wartung und offene Aufgaben.</div>
  <div><strong><a href="https://github.com/HWN-Robotik/" target="_blank" rel="noopener noreferrer">GitHub HWN-Robotik</a></strong></div>
  <div>Projekte und Quellcode der Robotik-Gruppe.</div>
  <div><strong><a href="https://github.com/HWN-Robotik/MobiController-Docs-Preview" target="_blank" rel="noopener noreferrer">MobiController-Docs auf GitHub</a></strong></div>
  <div>Quelltext dieser Dokumentationswebsite.</div>
</div>

## So nutzt du diese Dokumentation

**Anleitungen** zeigen dir, wie du eine konkrete Aufgabe ausführst. Achte dabei auf Voraussetzungen, die einzelnen Schritte und Möglichkeiten zur Funktionsprüfung.

**Technische Dokumentationsseiten** beschreiben Aufbau, Komponenten, Schnittstellen und Hintergründe. Sie helfen dir beim Verständnis und bei der Fehlersuche.

**[Archiv]({{ '/archiv/archiv.html' | relative_url }})** enthält historische Anleitungen, die nicht ungeprüft für neue Installationen verwendet werden sollten.

## Aktueller Stand

Für Entwicklungs-PCs ist in der vorhandenen Dokumentation **Ubuntu 24.04 mit ROS2 Jazzy** als aktuelle Umgebung angegeben. Die Installationsschritte für ROS2 Jazzy findest du unter [Entwicklungsumgebung]({{ '/ros2/ros2.html' | relative_url }}). Prüfe bei Arbeiten am realen Mobi zusätzlich die eingesetzte Hardware-, Image- und Firmwareversion.

> **Wichtig** Führe Bewegungsversuche mit dem realen Roboter nur in einer geeigneten, abgesicherten Umgebung und nach den geltenden Laborregeln durch.
