---
layout: default
title: Fehlersuche
parent: Erste Schritte
nav_order: 8
---

# Fehlersuche

<div style="display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);gap:.6rem 1rem;margin:1rem 0 1.5rem">
<div><strong>SSH nicht erreichbar</strong></div><div>IP-Adresse, Netzwerk, SSH-Konfiguration und Schlüssel prüfen.</div>
<div><strong>ROS2 fehlt</strong></div><div>Jazzy-Installation und <code>source /opt/ros/jazzy/setup.bash</code> prüfen.</div>
<div><strong>Agent fehlt</strong></div><div>Prozessstatus prüfen, gegebenenfalls vorübergehend manuell starten.</div>
<div><strong>Keine Topics</strong></div><div>Agent, Workspace und Static Peers auf beiden Geräten prüfen.</div>
<div><strong>Keine Nachrichten</strong></div><div>Talker/Listener, Domain und RMW-Einstellungen prüfen.</div>
<div><strong>Umrechnung ungeprüft</strong></div><div>Keine Bewegung auslösen; Einheitenumrechnung als Übung implementieren und Steuerkette vor dem Fahrtest prüfen.</div>
</div>

## Abschlusskontrolle

- [ ] SSH-Verbindung zu `mobi-sigma` funktioniert.
- [ ] ROS2 Jazzy ist auf beiden Geräten aktiv.
- [ ] Static Peers sind korrekt eingerichtet.
- [ ] micro-ROS Agent läuft.
- [ ] Talker/Listener-Test zwischen Mobi und PC funktioniert.
- [ ] Umrechnung wurde geprüft und Teleop-Test sicher abgeschlossen.

Der virtuelle Mobi wird unter [Mobi – virtuell]({{ '/mobi_virtuell/mobi_virtuell.html' | relative_url }}) dokumentiert.
