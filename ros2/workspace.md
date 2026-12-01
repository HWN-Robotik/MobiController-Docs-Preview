---
layout: default
title: ROS2-Workspace einrichten
parent: Entwicklungsumgebung
nav_order: 4
---

# ROS2-Workspace einrichten

Voraussetzung ist die abgeschlossene [ROS2-Jazzy-Installation]({{ '/ros2/jazzy_installieren.html' | relative_url }}).

## Workspace erstellen

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
```

## Erstes Package erstellen

Erstelle ein eigenes Package nach dem Tutorial [Erstes ROS2-Package erstellen]({{ '/tutorials/erstes_ros2_package.html' | relative_url }}). Das Package wird im Verzeichnis `~/ros2_ws/src` angelegt.

## Abhängigkeiten installieren

`rosdep` bei der ersten Verwendung initialisieren, falls noch nicht geschehen:

```bash
sudo rosdep init
rosdep update
```

Falls `rosdep` bereits initialisiert ist, nur `rosdep update` ausführen.

```bash
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y --rosdistro jazzy
```

## Workspace bauen

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
```

## Workspace aktivieren und prüfen

```bash
source ~/ros2_ws/install/setup.bash
colcon list
```

`colcon list` zeigt die erkannten Pakete. Das im Tutorial erstellte Package sollte aufgeführt sein.

**Hinweis** Das Einrichten des Workspaces ersetzt nicht das Klonen der Mobi-Projektpakete. Deren konkrete Repository-Adressen und Abhängigkeiten werden separat dokumentiert.

Weitere Informationen bietet die <a href="https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-A-Workspace/Creating-A-Workspace.html" target="_blank" rel="noopener noreferrer">offizielle ROS2-Workspace-Anleitung</a>.

## Nächster Schritt

[Visual Studio Code einrichten]({{ '/ros2/vscode.html' | relative_url }})
