---
layout: default
title: Mobi vorbereiten
parent: Erste Schritte
nav_order: 3
---

# Mobi vorbereiten

**Nur bei der Erstinstallation** Freigegebenes Image auf die SD-Karte schreiben und den Raspberry Pi starten. Die [Image-Anleitung]({{ '/setup/mobi-image/image_verwenden.html' | relative_url }}) beschreibt zusätzlich `cloud-init`, Netplan und den Neustart. Prüfe vor der Übernahme, ob die Einstellungen zum eingesetzten Image passen. Bei einem bereits eingerichteten `mobi-sigma` diese Schritte überspringen.

Auf `mobi-sigma` bei lokalem Zugriff den Hostnamen prüfen.

```bash
hostnamectl
```

Falls erforderlich, setzen und die Zuordnung in `/etc/hosts` anpassen.

```bash
sudo hostnamectl set-hostname mobi-sigma
sudo nano /etc/hosts
```

Den Eintrag für `127.0.1.1` auf `mobi-sigma` setzen. Die dokumentierte Mobi-IP lautet `10.94.160.56`. Bei einer Neuinstallation die Netzwerkeinstellungen anhand der Image-Anleitung prüfen, einschließlich `cloud-init`, Netplan und ROS-Domain. IP-Änderungen nur mit lokalem Zugriff durchführen, damit die SSH-Verbindung nicht verloren geht. Anschließend den Mobi neu starten und vom PC prüfen.

```bash
ping -c 3 10.94.160.56
```

### Update-Prüfung bei der Anmeldung

Auf dem Mobi sollen zeitaufwendige Update-Hinweise beim SSH-Login entfallen. Vorhandene MOTD-Skripte prüfen. Dies betrifft nur Anmeldehinweise, nicht die reguläre Systemaktualisierung.

```bash
ls -l /etc/update-motd.d/90-updates-available /etc/update-motd.d/91-release-upgrade
```

Nur vorhandene Skripte deaktivieren.

```bash
for script in /etc/update-motd.d/90-updates-available /etc/update-motd.d/91-release-upgrade; do
  if [ -f "$script" ]; then sudo chmod a-x "$script"; fi
done
```

**Erwartet** Die deaktivierten Skripte werden bei der nächsten Anmeldung nicht mehr ausgeführt. Andere Update-Prüfungen können weiterhin stattfinden. Reguläre Paketupdates bleiben möglich.

## Nächster Schritt

[SSH-Verbindung einrichten]({{ '/setup/ssh_einrichten.html' | relative_url }})
