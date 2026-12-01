---
layout: default
title: Firmware
has_children: true
parent: Entwicklung & Wartung
nav_order: 1
---

# Firmware

Die STM32-Firmware steuert die hardwarenahen Funktionen des Mobi und stellt ROS2-Schnittstellen über micro-ROS bereit.

Der dokumentierte Controller ist ein STM32L452RE auf dem NUCLEO-L452RE-P. Die technischen Details und Build-Voraussetzungen stehen im [Firmware-Repository](https://github.com/HWN-Robotik/MobiController-MicroROS-Firmware){:target="_blank" rel="noopener noreferrer"}.

## Übersicht

Die Firmware ist in drei Bereiche gegliedert.

| Bereich | Inhalt |
|---|---|
| [Modulübersicht]({{ '/firmware/moduluebersicht/moduluebersicht.html' | relative_url }}) | Aufbau der Firmware, FreeRTOS, micro-ROS und Module wie Motorsteuerung, Encoder, IMU, Ultraschall, LEDs, Pozyx und Energiemanagement |
| [Firmware aktualisieren]({{ '/firmware/update.html' | relative_url }}) | Firmware auf den STM32 übertragen |
| [uROS Template]({{ '/setup/uros.html' | relative_url }}) | Vorlage für die micro-ROS-Entwicklung |

Die [ROS2-Schnittstellen]({{ '/firmware/interfaces.html' | relative_url }}) des realen Mobi sind unter „Mobi – real“ eingeordnet.
