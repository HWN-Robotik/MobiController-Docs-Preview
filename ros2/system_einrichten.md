---
layout: default
title: System einrichten
parent: Entwicklungsumgebung
nav_order: 2
---

# System einrichten

Voraussetzung ist Ubuntu 24.04 (Noble). Version prüfen:

```bash
lsb_release -a
```


## Spracheinstellungen festlegen

UTF-8-Einstellung prüfen:

```bash
locale
```

Falls keine UTF-8-Locale eingerichtet ist:

```bash
sudo apt update
sudo apt install locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8
locale
```

## Erforderliche Paketquellen aktivieren

Ubuntu Universe aktivieren:

```bash
sudo apt install software-properties-common
sudo add-apt-repository universe
```

ROS2-Paketquellen über `ros2-apt-source` einrichten:

```bash
sudo apt update && sudo apt install curl -y
export ROS_APT_SOURCE_VERSION=$(curl -fsSL -o /dev/null -w '%{url_effective}' https://github.com/ros-infrastructure/ros-apt-source/releases/latest | awk -F/ '{print $NF}')
. /etc/os-release
curl -fL -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.${UBUNTU_CODENAME:-${VERSION_CODENAME}}_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb
```

## System aktualisieren

Paketquellen prüfen und System aktualisieren. `sudo apt update` muss ohne Fehler abgeschlossen werden.

```bash
sudo apt update
sudo apt upgrade
```

## Nächster Schritt

[ROS2 installieren]({{ '/ros2/jazzy_installieren.html' | relative_url }})
