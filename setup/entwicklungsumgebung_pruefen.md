---
layout: default
title: Entwicklungsumgebung prüfen
parent: Erste Schritte
nav_order: 2
---

# Entwicklungsumgebung prüfen

Auf `roblab01` ausführen.

```bash
lsb_release -rs
source /opt/ros/jazzy/setup.bash
printenv ROS_DISTRO
```

**Erwartet** `24.04` und `jazzy`.

Falls ROS2 fehlt, zuerst die [Entwicklungsumgebung]({{ '/ros2/ros2.html' | relative_url }}) einrichten. Die [ROS2-Jazzy-Installation]({{ '/ros2/jazzy_installieren.html' | relative_url }}) beschreibt die Einrichtung.

## Nächster Schritt

[Mobi vorbereiten]({{ '/setup/mobi_vorbereiten.html' | relative_url }})
