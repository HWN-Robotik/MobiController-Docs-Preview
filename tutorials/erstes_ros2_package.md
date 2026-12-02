---
layout: default
title: T1 – Erstes ROS2-Package erstellen
parent: Tutorials
nav_order: 1
---

# T1 – Erstes ROS2-Package erstellen

**Themenbereich:** ROS2-Grundlagen und Visualisierung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T01.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Erstelle ein Python-Package, das regelmäßig ROS2-Nachrichten veröffentlicht. Wir erstellen ein Python-Package mit einer ROS2-Node, die jede Sekunde eine Nachricht veröffentlicht.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Package erstellen.
- Publisher und Timer programmieren.
- Build und Topic prüfen.

## Voraussetzungen

- Ubuntu 24.04 mit ROS2 Jazzy
- Eingerichteter [ROS2-Workspace]({{ '/ros2/workspace.html' | relative_url }})
- Terminal und Texteditor

## Package erstellen

Terminal öffnen und ROS2 aktivieren.

```bash
source /opt/ros/jazzy/setup.bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python --license Apache-2.0 --dependencies rclpy std_msgs mobi_hello
```

Das Package liegt anschließend unter `~/ros2_ws/src/mobi_hello`.

## ROS2-Node programmieren

Datei öffnen.

```bash
nano ~/ros2_ws/src/mobi_hello/mobi_hello/hello_node.py
```

Folgenden Code einfügen.

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class HelloNode(Node):
    def __init__(self):
        super().__init__('hello_node')
        self.publisher = self.create_publisher(String, 'mobi_hello', 10)
        self.counter = 0
        self.timer = self.create_timer(1.0, self.publish_message)

    def publish_message(self):
        msg = String()
        msg.data = f'Hallo Mobi {self.counter}'
        self.publisher.publish(msg)
        self.get_logger().info(msg.data)
        self.counter += 1


def main(args=None):
    rclpy.init(args=args)
    node = HelloNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
```

Speichern mit `Strg + O`, `Enter` und `Strg + X`.

## Startbefehl registrieren

Die Datei `setup.py` öffnen.

```bash
nano ~/ros2_ws/src/mobi_hello/setup.py
```

Im vorhandenen Abschnitt `entry_points` den Eintrag ergänzen. Den übrigen Dateiinhalt beibehalten.

```python
entry_points={
    'console_scripts': [
        'hello_node = mobi_hello.hello_node:main',
    ],
},
```

## Package bauen

```bash
cd ~/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build --packages-select mobi_hello --symlink-install
source install/setup.bash
```

**Erwartet** Der Build endet ohne Fehler.

## Node starten

```bash
ros2 run mobi_hello hello_node
```

**Erwartet** Im Terminal erscheint jede Sekunde `Hallo Mobi` mit fortlaufender Nummer. Dieses Terminal geöffnet lassen.

## Topic prüfen

Ein zweites Terminal öffnen.

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic list
ros2 topic echo /mobi_hello
```

**Erwartet** Nachrichten mit `data: Hallo Mobi ...` erscheinen. Beide Terminals mit `Strg + C` beenden.

## Kleine Übung

Ändere das Zeitintervall von `1.0` auf `0.5` Sekunden. Baue das Package erneut und prüfe, ob jetzt zwei Nachrichten pro Sekunde erscheinen.

## Fehlersuche

| Problem | Prüfung |
| --- | --- |
| `Package 'mobi_hello' not found` | `source ~/ros2_ws/install/setup.bash` im aktuellen Terminal ausführen |
| `No executable found` | `entry_points` in `setup.py` prüfen und erneut bauen |
| Keine Topic-Nachrichten | Prüfen, ob die Node im ersten Terminal läuft |
| Python-Importfehler | `rclpy` und `std_msgs` sowie den Build prüfen |

## Erwartetes Ergebnis

mobi_hello lässt sich starten und veröffentlicht nummerierte Nachrichten.

## Nächster Schritt

[T2 – RViz2 – ROS2-Daten visualisieren]({{ '/tutorials/rviz2.html' | relative_url }})
