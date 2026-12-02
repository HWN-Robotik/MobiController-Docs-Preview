---
layout: default
title: T19 – Mobi mit MATLAB
parent: Tutorials
nav_order: 19
---

# T19 – Mobi mit MATLAB

**Themenbereich:** MATLAB und ROS2

[PDF herunterladen]({{ '/assets/pdf/tutorials/T19.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Erfasse Mobi-Sensordaten in MATLAB und speichere sie zur Auswertung. Sensordaten von Mobi empfangen, visualisieren und speichern. Fahrbefehle zunächst nur auf einem Testtopic erzeugen.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- QoS prüfen.
- IMU-Daten erfassen.
- Diagramme und CSV erzeugen.

## Voraussetzungen

[T18 – MATLAB und ROS2]({{ '/tutorials/matlab_ros2.html' | relative_url }}) und [T4 – Funktionstest am realen Mobi]({{ '/tutorials/funktionstest_mobi.html' | relative_url }}). Für mobi-sigma gilt die geprüfte Labor-Discovery; für Simulation auf demselben Rechner Domain 42. Nur eine Umgebung gleichzeitig verwenden.

## Schnittstellen prüfen

```bash
ros2 topic list -t
ros2 topic info /imu -v
ros2 topic info /battery_state -v
ros2 topic type /encoders
```

Die reale Schnittstelle ist unter [ROS2-Schnittstellen]({{ '/firmware/interfaces.html' | relative_url }}) dokumentiert. Nicht jedes Topic existiert auch in der Simulation. Encoder-Nachrichten benötigen die passenden projektspezifischen Message-Definitionen; bei Bedarf mit `ros2genmsg` aus dem passenden Schnittstellenpaket erzeugen. Keine Nachrichtentypen erraten.

## IMU-Daten erfassen

Beispiel für das reale Gerät nach erfolgreicher Discovery-Prüfung. Für die Simulation die Domain und das tatsächliche IMU-Topic entsprechend ersetzen.

```matlab
node = ros2node('/matlab_mobi',0);
imu = ros2subscriber(node,'/imu','sensor_msgs/Imu', ...
    'Reliability','besteffort');
n = 100;
t = zeros(n,1);
wz = zeros(n,1);
for k = 1:n
    m = receive(imu,10);
    t(k) = double(m.header.stamp.sec) + ...
        double(m.header.stamp.nanosec)*1e-9;
    wz(k) = m.angular_velocity.z;
end
plot(t-t(1),wz); grid on
xlabel('Zeit [s]'); ylabel('Winkelgeschwindigkeit [rad/s]');
writetable(table(t-t(1),wz,'VariableNames',{'t_s','wz_rad_s'}), ...
    'imu_messung.csv');
```

Prüfe Zeitstempel, Vorzeichen und Messwerte im Stillstand. Wiederhole die Messung bei einer sicheren Lageänderung. Bei Zeitüberschreitung Topic, Typ und QoS prüfen. Weitere Sensoren nach demselben Prinzip integrieren; Akkuspannung beim Standardtyp `sensor_msgs/BatteryState` über `voltage` auslesen.

## Steuerbefehle vorbereiten

```matlab
pub = ros2publisher(node,'/matlab_test/twist','geometry_msgs/Twist');
cmd = ros2message(pub);
cmd.linear.x = 0.1;
cmd.angular.z = 0.0;
send(pub,cmd);
```

Im ROS2-Terminal mit `ros2 topic echo /matlab_test/twist` prüfen. Dieses Testtopic steuert keinen Roboter. Die Werte sind ein SI-Beispiel. Die Umrechnung für die reale Firmware, Grenzwerte und Stoppfunktion bleiben studentische Aufgaben gemäß [T5 – Tastatursteuerung mit Teleop]({{ '/tutorials/teleop_keyboard.html' | relative_url }}). Erst nach deren Prüfung und Freigabe darf eine Verbindung zur tatsächlichen Fahrsteuerung hergestellt werden.

## Abgabe

MATLAB-Skript, CSV-Datei, Diagramme, dokumentierte Nachrichtentypen und QoS sowie eine Prüfung des Test-Steuerbefehls. Alle Nodes nach dem Test mit `clear pub imu node` beenden.

## Erwartetes Ergebnis

Ein Skript erzeugt Diagramm und CSV; ein Twist-Befehl wird ausschließlich auf dem Testtopic geprüft.

## Nächster Schritt

[T20 – Tastatursteuerung mit MATLAB]({{ '/tutorials/matlab_teleop.html' | relative_url }})
