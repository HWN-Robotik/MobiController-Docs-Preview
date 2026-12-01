---
layout: default
title: SSH-Verbindung einrichten
parent: Erste Schritte
nav_order: 4
---

# SSH-Verbindung einrichten

Alle folgenden Befehle auf `roblab01` ausführen.

1. Vorhandenen Schlüssel prüfen.

   ```bash
   ls -l ~/.ssh/id_mobi ~/.ssh/id_mobi.pub
   ```

2. Falls kein Schlüsselpaar vorhanden ist, erzeugen. **Vorhandene Schlüssel nicht überschreiben.**

   ```bash
   ssh-keygen -t ed25519 -f ~/.ssh/id_mobi
   ```

3. SSH-Konfiguration anlegen oder öffnen.

   ```bash
   mkdir -p ~/.ssh
   chmod 700 ~/.ssh
   touch ~/.ssh/config
   chmod 600 ~/.ssh/config
   nano ~/.ssh/config
   ```

   Folgenden Eintrag ergänzen.

   ```sshconfig
   Host mobi-sigma
       HostName 10.94.160.56
       User mobi
       IdentityFile ~/.ssh/id_mobi
   ```

4. Verbindung mit Passwort testen. Den angezeigten Host-Fingerabdruck vor dem Bestätigen mit dem bekannten Fingerabdruck des Mobis abgleichen.

   ```bash
   ssh mobi-sigma
   exit
   ```

5. Öffentlichen Schlüssel übertragen und erneut verbinden.

   ```bash
   ssh-copy-id -i ~/.ssh/id_mobi.pub mobi-sigma
   ssh mobi-sigma
   ```

**Erwartet** Anmeldung mit SSH-Schlüssel.

### Optional mit VSCode arbeiten

1. Auf `roblab01` die Erweiterung <a href="https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh" target="_blank" rel="noopener noreferrer">Remote - SSH</a> installieren.
2. In VSCode `F1` drücken, `Remote-SSH: Connect to Host…` wählen und `mobi-sigma` auswählen.
3. Mit **Open Folder** `/home/mobi` öffnen.

**Erwartet** Dateien und Terminal auf `mobi-sigma` sind in VSCode verfügbar.

## Nächster Schritt

[Static Peers einrichten]({{ '/setup/static_peers_einrichten.html' | relative_url }})
