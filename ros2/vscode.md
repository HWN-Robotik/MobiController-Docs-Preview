---
layout: default
title: Visual Studio Code einrichten
parent: Entwicklungsumgebung
nav_order: 5
---

# Visual Studio Code einrichten

## Installation

Visual Studio Code über die <a href="https://code.visualstudio.com/docs/setup/linux" target="_blank" rel="noopener noreferrer">offizielle Linux-Anleitung</a> installieren.

Installation prüfen:

```bash
code --version
```

## Erweiterungen

In VSCode unter **Erweiterungen** installieren:

- **Python** für Python-Entwicklung
- **C/C++** für C++-Entwicklung
- **Remote - SSH** für die Arbeit auf `mobi-sigma`

## Lokalen Workspace öffnen

1. VSCode starten.
2. **Datei → Ordner öffnen** auswählen.
3. Den Ordner `~/ros2_ws` öffnen.

## Verbindung zu Mobi-Sigma

Voraussetzung ist die eingerichtete [SSH-Verbindung]({{ '/setup/ssh_einrichten.html' | relative_url }}).

1. In VSCode die Befehlspalette mit `Strg+Shift+P` öffnen.
2. **Remote-SSH: Connect to Host** auswählen.
3. `mobi-sigma` auswählen.
4. Auf dem Mobi den gewünschten Projektordner öffnen.

**Erwartet** VSCode zeigt unten links die aktive SSH-Verbindung an.

## Nächster Schritt

[Gazebo installieren]({{ '/ros2/gazebo.html' | relative_url }}) (optional)

Ohne Simulation oder Navigation direkt zu [Erste Schritte]({{ '/setup/setup.html' | relative_url }}).
