---
layout: default
title: Deckenkamera
parent: Infrastruktur
nav_order: 2
---

# Deckenkamera

Die Deckenkamera stellt ein Webinterface und einen RTSP-Videostream bereit. Voraussetzung ist der Zugriff auf das Labornetz. Zugangsdaten werden in der Lehrveranstaltung bekanntgegeben.

## Webinterface

[Webinterface öffnen](https://10.94.160.3){:target="_blank" rel="noopener noreferrer"}

![Webinterface der Deckenkamera]({{ '/assets/imgs/robotiklabor/deckenkamera_webinterface.png' | relative_url }})

Mit den bereitgestellten Zugangsdaten anmelden und das Livebild öffnen.

**Hinweis** Die Kamera verwendet laut bisheriger Dokumentation ein selbstsigniertes TLS-Zertifikat. Vor einer Ausnahme die Identität der Kamera mit der Laborbetreuung prüfen.

## RTSP-Videostream

```text
rtsp://10.94.160.3:554/h264Preview_01_main
```

Den Stream in einem RTSP-fähigen Client öffnen und die Zugangsdaten eingeben. Falls der Client Zugangsdaten in der URL benötigt, lautet das Schema:

```text
rtsp://benutzername:passwort@10.94.160.3:554/h264Preview_01_main
```

Keine Zugangsdaten in Quellcode oder Git speichern.

Für eigene Anwendungen eignen sich [MATLAB ipcam](https://de.mathworks.com/help/matlab/supportpkg/ipcamera.ipcam.html){:target="_blank" rel="noopener noreferrer"} und [OpenCV für Python](https://pypi.org/project/opencv-python/){:target="_blank" rel="noopener noreferrer"}.

## Funktionstest

- Webinterface öffnen und Livebild prüfen.
- RTSP-Stream öffnen und auf laufende Bildaktualisierung achten.
- Bei Fehlern Netzwerkzugang, Zugangsdaten und Stream-Adresse prüfen.

## Nächster Schritt

[ArUco-Tags]({{ '/laborinfrastruktur/aruco.html' | relative_url }})
