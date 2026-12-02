---
layout: default
title: T6 – Steuerung mit Gamepad
parent: Tutorials
nav_order: 6
---

# T6 – Steuerung mit Gamepad

**Themenbereich:** Inbetriebnahme und manuelle Steuerung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T06.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Setze Gamepad-Eingaben in ROS2-Geschwindigkeitsbefehle um. Ziel ist die Steuerung über ein Gamepad. Prüfe zunächst die Eingaben und Geschwindigkeitsbefehle ohne Fahrbewegung. Die Einheitenumrechnung für den realen Mobi muss vor einem Fahrtest geprüft sein. Die folgenden älteren Treiberanweisungen sind unter Ubuntu 24.04 noch nicht verifiziert.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Joy-Nachrichten auswerten.
- Achsen zuordnen.
- Freigabetasten prüfen.

## Xbox-Gamepad und Treiber

Zunächst USB oder Bluetooth mit dem vorhandenen Linux-Treiber testen. Die folgenden xone-Schritte sind historische Hinweise, keine bestätigte Jazzy-Installationsanleitung. Kernelmodule nur nach Freigabe durch die Laborbetreuung installieren.

{: .note}
Schritte zum testen des Gamepads sind [hier](#testen-des-gamepads) zu finden.

Um ein XBox gamepad in Linux verwenden zu können, muss der entsprechende Treiber installiert werden.
Dies wird hier erklärt. 

### Voraussetzungen

- Ein Xbox Gamepad.
- Ein Xbox Wireless Adapter.

### Installation Kernel Module

Um das Xbox Gamepad unter Linux verwenden zu können, muss zuerst ein Kernel Modul installiert werden.
Ebenfalls muss der Benutzer der passenden Gruppe zugewiesen werden.

#### Voraussetzungen installieren

{: .note}
Der Befehl `nala` kann durch `apt` ersetzt werden, falls `nala` nicht vorhanden ist.

{: .warning}
Nach einem Kernel Update müssen die entsprechenden Header manuell nachinstalliert werden.
Dies wird im Abschnitt [Linux Kernel Header updaten/neu installieren](#linux-header-updatenneu-installieren) erklärt.

1. Zuerst müssen die "Prerequisites" installiert werden:

   ```bash
   sudo nala install dkms cabextract linux-headers-$(uname -r)
   ```

2. Anschließend muss der Raspberry einmal neu gestartet werden.

   ```bash
   sudo reboot
   ```

3. Einen Ordner für das Repository erstellen

   ```bash
   mkdir ~/software
   ```

#### Linux Kernel Module installieren

{: .source}
<https://github.com/medusalix/xone>

1. Xbox Gamepad und/oder Wireless Adapter abstecken.

2. Repository herunterladen:

   ```bash
   cd ~/software && git clone https://github.com/medusalix/xone
   ```

3. `xone` installieren:

   ```bash
   cd xone
   sudo ./install.sh --release
   ```

4. Firmware für den Wireless Adapter herunterladen:

   ```bash
   sudo xone-get-firmware.sh
   ```

5. Xbox Wireless Adapter anstecken und Gamepad einschalten.

#### Gruppe für Benutzer konfigurieren

{: .source}
<https://stackoverflow.com/a/13220622/15692454>

1. Die Gruppe herausfinden:

   ```bash
   ls -l /dev/input/
   ```

   Die Ausgabe sollte wie folgt oder ähnlich aussehen:

   ```bash
   ...
   crw-rw---- 1 root input 13, 64 Aug 21 23:14 event0
   crw-rw---- 1 root input 13, 65 Aug 21 23:14 event1
   crw-rw---- 1 root input 13, 66 Aug 21 23:14 event2
   ...
   ```

   Jetzt die Gruppe notieren, welche für die `event*` angezeigt werden. In diesem Fall ist sie `input`.

2. Nun kann der Benutzer der Gruppe hinzugefügt werden. Dafür muss die Gruppe aus Schritt 1 in folgendem Befehl eingefügt werden:

   ```bash
   sudo usermod -aG GRUPPE $USER
   ```

### Fehler Beheben

Falls sich der Xbox Controller nicht mehr verbinden lässt können folgende Optionen helfen.

#### Linux Header updaten/neu installieren

{: .note}
Der Befehl `nala` kann durch `apt` ersetzt werden, falls `nala` nicht vorhanden ist.

Nach einem Kernel update müssen die entsprechenden Header installiert werden.
Dazu muss volgender Befehel ausgeführt werden.

```bash
sudo nala install dkms cabextract linux-headers-$(uname -r)
```

Anschließend muss noch neugestartet werden.

``` bash
sudo reboot now
```

#### xone Kernel Module updaten

Falls das Gamepad nach dem installieren der passenden Linux Header immer noch nicht funktionieren sollte,
kann noch das *xone* Kernel Module aktualliesiert werden.
Dauzu müssen folgende Schritte ausgeführt werden:

1. Xbox Gamepad und/oder Wireless Adapter abstecken.

2. Aktuell installierte Version entfernen.

   ```bash
   cd ~/software/xone
   sudo ./uninstall.sh
   ```

3. System Neustarten

   ```bash
   sudo reboot now
   ```

4. Repository updaten:

   ```bash
   cd ~/software && git pull
   ```

5. `xone` installieren:

   ```bash
   cd xone
   sudo ./install.sh --release
   ```

6. Firmware für den Wireless Adapter herunterladen:

   ```bash
   sudo xone-get-firmware.sh
   ```

7. Xbox Wireless Adapter anstecken und Gamepad einschalten.

## Gamepad-Node

In diesem Dokument wird erklärt wie ein Gamepad in ROS2 verwendet werden kann. Damit der Topic `/joy` mit dem Type `sensor_msgs/Joy`  gepublished werden kann.

{: .note}
Um einen Xbox Gamepad mit Linux verwenden zu können muss der [Treiber installiert](#xbox-gamepad-und-treiber) sein.
Auf dem Mobi ist dies berreits erledigt.

### Joy Node starten

{: .note }
Vor dem Verwenden des Gamepads in ROS2 ist es empfehlenswert zu überprüfen ob dieses von Linux erkannt wird. Siehe Abschnitt "[Testen des Gamepads](#jstest-gtk)".

Um die Eingaben auf dem Gamepad in einem ROS Topic zu publishen kann das [joy](https://index.ros.org/p/joy/#jazzy){:target="_blank" rel="noopener noreferrer"} Package verwendet werden.

1. Verfügbare Gamepads auflisten:

   ```bash
   ros2 run joy joy_enumerate_devices
   ```

   Die Ausgabe sollte etwa wie folgt aussehen:

   ```bash
   Joystick Device ID : Joystick Device Name
   -----------------------------------------
                    0 : Xbox Series X Controller
   ```

2. Starten der Joy Node:

   Da der Standardwert der ID 0 ist, kann im obigen Fall die Node mit folgendem Befehl gestartet werden:

   ```bash
   ros2 run joy joy_node
   ```

   Ist die ID nicht 0, so kann mit folgendem Befehlt die ID angegeben werden:

   ```bash
   ros2 run joy joy_node --ros-args -p device_id:=DEVICE_ID
   ```

3. Nun kann der Topic ausgegeben werden:

   ```bash
   ros2 topic echo /joy
   ```

### Testen des Gamepads

Hier sind verschiedene Möglichkeiten das Gamepad zu testen.

#### Jstest-gtk

{: .note}
Der Befehl `nala` kann durch `apt` ersetzt werden, falls `nala` nicht vorhanden ist.

Mit jstest-gtk kann die Funktion des Gamepads in Linux getestet werden.

1. jstest-gtk installieren:

   ```bash
   sudo nala install jstest-gtk
   ```

2. Gamepad anschließen.

3. Jstest-gtk öffnen:

   ```bash
   jstest-gtk
   ```

4. Das Gamepad mit doppelklick auswählen.

5. Tasten drücken und Sticks bewegen.

#### ROS2 Joy Tester

{: .source}
<https://github.com/joshnewans/joy_tester>

Joy Tester ermöglicht es den `/joy` Topic grafisch anzuzeigen. Damit lässt sich die Funktion des Gamepads in ROS überprüfen.

1. In den `src` Ordner eines ROS2 Workspaces wechseln. z.B. mit:

   ```bash
   cd ~/ros2_ws/src
   ```

2. Joy Tester Node herunterladen:

   ```bash
   git clone https://github.com/joshnewans/joy_tester.git
   ```

3. Workspace builden

   ```bash
   cd ~/ros2_ws
   colcon build
   ```

4. Joy Tester starten:

   ```bash
   ros2 run joy_tester test_joy
   ```

## Geschwindigkeitsbefehle erzeugen

Nur in einer isolierten Test-Domain ohne reale Roboter starten. In allen beteiligten Terminals `export ROS_DOMAIN_ID=42`, `export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, `unset ROS_STATIC_PEERS` und `unset ROS_LOCALHOST_ONLY` ausführen. Prüfe die tatsächliche Topic-Zuordnung und die Werte vor einer Verbindung mit der Motorsteuerung. Launch-Argumente mit `ros2 launch teleop_twist_joy teleop-launch.py --show-args` prüfen.

{: .source}
<https://github.com/ros2/teleop_twist_joy>

Um einen Roboter mit einem Gamepad steuern zu können, ist es nötig den `/joy` *Topic* mit dem Typ `sensor_msgs/Joy` des Gamepads in einen `geometry_msgs/Twist` *Topic* umzuwandeln, dieser heißt im Normalfall `/cmd_vel`.
Folgend wird erklärt wie dies erreicht werden kann.

### Installation Teleop Twist Joy

Um das [ROS Package](https://github.com/ros2/teleop_twist_joy){:target="_blank" rel="noopener noreferrer"} zu installieren, muss folgender Befehl ausgeführt werden.

```bash
sudo apt install ros-jazzy-joy ros-jazzy-teleop-twist-joy
```

### Starten der Node

Die *Node* kann mit folgendem Befehl gestartet werden.

```bash
ros2 launch teleop_twist_joy teleop-launch.py joy_config:=xbox
```

### Konfigurieren

Die *Node* ermöglicht es diese mittels Parametern zu konfigurieren. Dies lässt sich am einfachsten mittels einer Konfigurationsdatei machen.
Folgend wird eine Beispielkonfiguration gezeigt, alle verfügbaren Parameter sind auf [GitHub](https://github.com/ros2/teleop_twist_joy?tab=readme-ov-file#parameters){:target="_blank" rel="noopener noreferrer"} zu finden.

Die Konfigurationsdatei muss sich im `config` Ordner einer *Node* befinden. Daher ist der Dateipfad in etwa `~/<ros_ws_name>/src/<node_name>/config/joystick.yaml`.

```yaml
teleop_node:
  ros__parameters:
    axis_linear:  # Left thumb stick vertical
      x: 1
    scale_linear:
      x: 0.2
    scale_linear_turbo:
      x: 2.0

    axis_angular:  # Left thumb stick horizontal
      yaw: 0
    scale_angular:
      yaw: 0.2
    scale_angular_turbo:
      yaw: 2.0

    enable_button: 4  # Left trigger button
    enable_turbo_button: 5  # Right trigger button

    require_enable_button: true

    inverted_reverse: true
```

Nun kann die *Node* mit folgendem Befehl mit der obigen Config gestartet werden.

```bash
ros2 launch teleop_twist_joy teleop-launch.py config_filepath:="$HOME/ros2_ws/src/mein_package/config/joystick.yaml"
```

Es empfiehlt sich die `teleop_twist_joy` gemeinsam mit der `joy_node` mit einem *Launchfile* zu starten.

## Erwartetes Ergebnis

Joy- und Twist-Nachrichten reagieren nachvollziehbar auf Eingaben in isolierter Umgebung.

## Nächster Schritt

[T7 – IMU kalibrieren]({{ '/tutorials/imu_calib.html' | relative_url }})
