---
layout: default
title: T18 – MATLAB und ROS2
parent: Tutorials
nav_order: 18
---

# T18 – MATLAB und ROS2

**Themenbereich:** MATLAB und ROS2

[PDF herunterladen]({{ '/assets/pdf/tutorials/T18.pdf' | relative_url }}) <!-- pdf-download -->

## Aufgabenstellung

Verbinde MATLAB mit ROS2 und tausche Textnachrichten in beide Richtungen aus. Eine MATLAB-Node erstellen und Nachrichten in beide Richtungen mit ROS2 Jazzy austauschen. Keine Fahrbefehle senden.

## Lernziele

Nach Abschluss dieses Tutorials kannst du:

- Node erstellen.
- Publisher und Subscriber nutzen.
- Discovery prüfen.

## Voraussetzungen

[MATLAB einrichten]({{ '/ros2/matlab.html' | relative_url }}). Für den Test eine isolierte Umgebung mit Domain 42 verwenden. Beide Teilnehmer müssen sich gegenseitig per DDS entdecken können.

## Nachrichten empfangen

Auf Ubuntu in einem separaten Terminal (für einen Test auf demselben Rechner):

```bash
source /opt/ros/jazzy/setup.bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
unset ROS_STATIC_PEERS ROS_LOCALHOST_ONLY
ros2 topic pub -r 1 /matlab_test/in std_msgs/msg/String '{data: "Hallo MATLAB"}'
```

Bei getrennten Rechnern zuerst die isolierte Netzwerk-Discovery gemäß Entwicklungsumgebung einrichten. LOCALHOST nicht für rechnerübergreifende Kommunikation verwenden.

In MATLAB vor dem Erstellen der Node die Domain und für den lokalen Test die Discovery festlegen:

```matlab
setenv('ROS_DOMAIN_ID','42');
setenv('ROS_AUTOMATIC_DISCOVERY_RANGE','LOCALHOST');
setenv('ROS_STATIC_PEERS','');
setenv('ROS_LOCALHOST_ONLY','');
node = ros2node('/matlab_test',42);
sub = ros2subscriber(node,'/matlab_test/in','std_msgs/String');
msg = receive(sub,10);
disp(msg.data)
```

Erwartet wird `Hallo MATLAB`. Bei getrennter Umgebung die lokalen Discovery-Einstellungen durch die vereinbarte Konfiguration ersetzen.

## Nachrichten senden

Auf Ubuntu einen Subscriber starten:

```bash
ros2 topic echo /matlab_test/out
```

In MATLAB:

```matlab
pub = ros2publisher(node,'/matlab_test/out','std_msgs/String');
msg = ros2message(pub);
msg.data = 'Hallo ROS2';
for k = 1:5
    send(pub,msg);
    pause(1);
end
```

Erwartet werden Nachrichten im Ubuntu-Terminal. Danach in MATLAB `clear pub sub node` ausführen und die Testprozesse mit Ctrl+C beenden.

## Fehlersuche und Abgabe

Domain, Middleware, Discovery, Firewall und Nachrichtentyp prüfen. Bei geänderten Einstellungen MATLAB vollständig neu starten. Dokumentiere beide Kommunikationsrichtungen, Terminalausgaben und die verwendete Konfiguration.

<a href="https://www.mathworks.com/help/ros/gs/ros2-nodes.html" target="_blank" rel="noopener noreferrer">MathWorks ROS2-Netzwerkkommunikation</a>

## Erwartetes Ergebnis

MATLAB empfängt Hallo MATLAB und ROS2 empfängt Hallo ROS2.

## Nächster Schritt

[T19 – Mobi mit MATLAB]({{ '/tutorials/mobi_matlab.html' | relative_url }})
