---
layout: default
title: T10 – Kinematik und Radodometrie
parent: Tutorials
nav_order: 10
---

# T10 – Kinematik und Radodometrie

**Themenbereich:** Kinematik und Positionsbestimmung

[PDF herunterladen]({{ '/assets/pdf/tutorials/T10.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Entwickle für ein Hangfa-Discovery-Fahrwerk eine Node zur Positionsschätzung aus Encoderwerten. Entwickle eine ROS2-Node, die aus den Encoderwerten eines Mobi die Geschwindigkeit und relative Pose berechnet. Implementiere die Vorwärtskinematik und prüfe die inverse Kinematik zunächst rechnerisch. Die Lösung soll über Parameter an das jeweilige Fahrwerk angepasst werden können.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Geometrie ermitteln.
- Kinematik implementieren.
- Odometrie und TF prüfen.

## Voraussetzungen

- ROS2 Jazzy und ein eingerichteter [Workspace]({{ '/ros2/workspace.html' | relative_url }})
- [T1 – Erstes ROS2-Package erstellen]({{ '/tutorials/erstes_ros2_package.html' | relative_url }}) und [T4 – Funktionstest am realen Mobi]({{ '/tutorials/funktionstest_mobi.html' | relative_url }})
- [Antriebskinematik]({{ '/slam/antriebskinematik.html' | relative_url }}), [Odometrie]({{ '/slam/odometrie.html' | relative_url }}) und [Koordinatensysteme und TF]({{ '/slam/tf.html' | relative_url }})

## 1. Fahrwerk identifizieren

Wähle das tatsächlich vorhandene Fahrwerk gemäß [e) Fahrwerke]({{ '/mobi_hardware/fahrwerke.html' | relative_url }}). Die Beispielverbindung zu `mobi-sigma` aus T4 ist nur zu verwenden, wenn dieser Roboter deiner Aufgabe zugeordnet ist.

| Plattform | Modell | Zu ermittelnde Parameter |
|---|---|---|
| Q1 | Drei Omniwheels | Radien, Radpositionen, aktive Rollrichtungen |
| Q2 | Vier QMA-10-Räder | Radien, Radpositionen, tatsächliche Rollengeometrie und Rollrichtungen |
| C2 | Skid-Steer mit vier Rädern | Radien, Zuordnung links/rechts, effektive Spurweite |
| L1 | Skid-Steer mit Ketten | Wirksame Antriebsradien, Encoderzuordnung, effektive Spurweite |

Der klassische Differentialantrieb dient als rechnerisches Referenzmodell. Beim Q2 darf die Omniwheel- oder Mecanum-Matrix erst nach Prüfung der tatsächlichen Rollengeometrie gewählt werden.

Ermittle zusätzlich die Zählschritte pro Radumdrehung einschließlich Getriebeübersetzung und Zählverfahren. Dokumentiere Einheiten, Messverfahren, Vorzeichen und Unsicherheiten. Bei Ketten und ungelenkten Rädern ist die effektive Spurweite durch spätere Messungen zu kalibrieren.

## 2. Encoder-Schnittstelle prüfen

Auf dem Ubuntu-Entwicklungs-PC nach T4, ohne Fahrbefehle:

```bash
ros2 topic type /encoders
ros2 topic info /encoders -v
ros2 interface show mobi_interfaces/msg/EncodersStamped
ros2 interface show mobi_interfaces/msg/Encoders
ros2 topic echo /encoders --once
ros2 topic hz /encoders
```

Beende die Frequenzmessung mit `Ctrl+C`. Laut [Schnittstellenbeschreibung]({{ '/firmware/interfaces.html' | relative_url }}) enthält die Nachricht einen Header und vier Encoderfelder (`front_left`, `front_right`, `rear_left`, `rear_right`). Prüfe, welche Felder am eigenen Fahrwerk tatsächlich verwendet werden und ob die Werte kumulierte Zähler oder Inkremente sind. Prüfe Zeitstempel, Zählrichtung und Überlaufverhalten. Nicht verwendete Felder nicht als zusätzliche Räder interpretieren.

Falls der Nachrichtentyp lokal fehlt, installiere das zur Firmware passende Interface-Package gemäß [Mobi Interfaces]({{ '/ros2/mobi_interfaces.html' | relative_url }}). Prüfe Repository und Version vor dem Build.

## 3. Eigenes Package erstellen

Auf Ubuntu im bestehenden Workspace, nach Aktivierung von ROS2 und des Interface-Packages:

```bash
cd ~/ros2_ws/src
ros2 pkg create mobi_radodometrie --build-type ament_python \
  --dependencies rclpy mobi_interfaces nav_msgs geometry_msgs tf2_ros
```

Erstelle eine Python-Node und registriere ihren Einstiegspunkt `radodometrie` in `setup.py` gemäß T1. Verwende Parameter für Fahrwerk, Geometrie, Encoderzuordnung und Vorzeichen. Trenne die mathematischen Funktionen von der ROS2-Kommunikation. Falls NumPy verwendet wird, deklariere auch diese Abhängigkeit (`python3-numpy` in `package.xml`).

## 4. Kinematik und Integration entwickeln

Berechne aus den Encoderänderungen die Radwege und aus dem Zeitintervall die linearen Radgeschwindigkeiten. Für kumulierte Zähler gilt mit Zählschritten pro Radumdrehung $$N_i$$:

$$
\Delta s_i=2\pi r_i\frac{\Delta n_i}{N_i},\qquad u_i=\frac{\Delta s_i}{\Delta t}
$$

Nutze die erste Nachricht nur zur Initialisierung. Verwerfe ungültige Zeitintervalle, erkenne Zählerüberläufe und behandle Neustarts ohne künstlichen Positionssprung.

Berechne die Körpergeschwindigkeit $$\mathbf{v}=(v_x,v_y,\omega_z)^T$$ mit dem passenden Modell. Für klassische Omniwheels prüfe den Rang der Radmatrix; für den Q2 prüfe zuerst das Radprinzip. Integriere die Körpergeschwindigkeit im Odometrie-Koordinatensystem mit der unter Odometrie beschriebenen Mittelpunktmethode. Verwende Meter, Sekunden und Radiant.

Prüfe die inverse Kinematik rechnerisch durch Rückrechnung der Sollbewegung. Sende dabei keine Motorbefehle.

## 5. ROS2-Ausgabe implementieren

Veröffentliche `nav_msgs/msg/Odometry` auf `/wheel/odom` mit `header.frame_id = odom` und `child_frame_id = base_link`. Die Pose liegt in `odom`, der Twist in `base_link`. Verwende eine normierte Quaternion für die Orientierung, konsistente Messzeitstempel und begründete Kovarianzen. Nicht beobachtete Freiheitsgrade nicht als exakt bekannt kennzeichnen.

Veröffentliche optional die dynamische Transformation `odom -> base_link`. Verwende dafür einen Parameter, beispielsweise `publish_tf`, standardmäßig deaktiviert. Aktiviere ihn nur, wenn keine andere Node diese Transformation veröffentlicht. Bei späterer Sensorfusion kann der EKF die TF-Ausgabe übernehmen. `/odom` kann dann für die fusionierte Odometrie verwendet werden.

Baue das Package:

```bash
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select mobi_radodometrie
source install/setup.bash
```

## 6. Rechnerisch und in isolierter Umgebung testen

Teste zunächst die mathematischen Funktionen mit selbst erzeugten Encoderfolgen. Verwende für Tests mit ROS2 auf demselben PC in allen Testterminals:

```bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS
unset ROS_LOCALHOST_ONLY
```

Domain 42 nicht für reale Roboter verwenden. Starte keine realen Steuerungsnodes in dieser Umgebung. Erzeuge Testdaten mit einer eigenen Test-Node oder verwende eine zuvor aufgezeichnete Encoder-Bag. Prüfe, dass die Zeitbasis konsistent ist. Die Simulation liefert nicht zwingend dieselbe Encoder-Nachricht wie die reale Firmware; ein Adapter oder synthetische Testdaten sind dann erforderlich.

Starte deine implementierte Node:

```bash
ros2 run mobi_radodometrie radodometrie
```

In einem zweiten Terminal mit gleicher Umgebung:

```bash
ros2 topic echo /wheel/odom --once
ros2 topic hz /wheel/odom
ros2 run tf2_ros tf2_echo odom base_link
```

Der letzte Befehl setzt eine aktive TF-Quelle voraus. In RViz2 kann die Odometrie mit Fixed Frame `odom` angezeigt werden.

| Test | Erwartetes Ergebnis |
|---|---|
| Stillstand | Keine Änderung der Pose |
| Geradeausfahrt | Positive Längsbewegung, keine ideale Drehung |
| Drehung am Stand | Änderung der Orientierung, idealerweise keine Translation |
| Seitwärtsfahrt (nur holonom) | Quergeschwindigkeit und passende Poseänderung |
| Vorwärts- und inverse Kinematik | Übereinstimmung innerhalb begründeter numerischer Toleranz |
| Ungültige Zeitstempel oder Zählerreset | Kein künstlicher Positionssprung |

## 7. Am realen Mobi validieren

Erst nach erfolgreichem rechnerischem Test und Freigabe im Labor. Verwende ein neues Terminal mit der realen ROS2-Konfiguration aus Erste Schritte, nicht die Simulationsdomain. Prüfe den Zielroboter und die Publisher vor dem Start. Die Odometrie-Node sendet keine Fahrbefehle.

Fahrbewegungen nur mit geprüfter Einheitenumrechnung aus T5, freiem Fahrbereich, niedriger Geschwindigkeit und verfügbarer Stoppmöglichkeit durchführen. Miss eine gerade Strecke, eine Drehung und eine geschlossene Fahrstrecke; bei holonomen Antrieben zusätzlich eine Seitwärtsstrecke. Vergleiche die Odometrie mit unabhängigen Messungen, optional mit ArUco nach T12. Dokumentiere Abweichungen vor und nach Kalibrierung.

## Abgabe

- ROS2-Package mit Quellcode, Parametern und reproduzierbarer Startanleitung
- Skizze des Fahrwerks mit Radzuordnung und Koordinatensystem
- Herleitung der verwendeten Kinematik und dokumentierte Messparameter
- Rechnerische Tests, ROS2-Ausgaben und Messwerttabelle mit Positions- und Winkelfehlern
- Diskussion von Schlupf, Drift und Grenzen des Modells

Die konkrete Implementierung und Kalibrierung sind Teil der Aufgabe. Ein realer Fahrtest ist erst nach Freigabe erforderlich.

## Erwartetes Ergebnis

Eine Node veröffentlicht Radodometrie auf /wheel/odom; Parameter und Fehler sind dokumentiert.

## Nächster Schritt

[T11 – Sensorfusion mit EKF]({{ '/tutorials/sensorfusion_ekf.html' | relative_url }})
