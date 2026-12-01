---
layout: default
title: Modulübersicht
has_children: false
parent: Firmware
grand_parent: Entwicklung & Wartung
nav_order: 1
---

# Modulübersicht

Die Firmware auf dem STM32 des Mobis verwendet MicroROS mittels FreeRTOS und des STM32 Hardware abstraction layer (HAL).

In diesem Abschnitt wird der Aufbau der Firmware und der darin implementierten Treibern erläutert.

## MicroROS für den STM32

Der verlinkte Humble-Branch ist ein älterer Referenzstand und nicht als Jazzy-Installationsanleitung zu verwenden.

Das Setup eines MicroROS Projektes für den STM32 erfolgt mit der Hilfe des [micro-ROS/micro_ros_stm32cubemx_utils](https://github.com/micro-ROS/micro_ros_stm32cubemx_utils/tree/humble){:target="_blank" rel="noopener noreferrer"} Repositorys.
Ebenfalls Hilfreich ist das Repository [lFatality/stm32_micro_ros_setup](https://github.com/lFatality/stm32_micro_ros_setup){:target="_blank" rel="noopener noreferrer"}.

## Bootprozess vor FreeRTOS/MicroROS

Wir die meisten `C` Programme, ist auch in der Firmware der Entrypoint die `int main(void)` Funktion.
Diese befindet sich in der `main.c` Datei.
Hier werden die Peripheriegeräte und deren Treiber initialisiert und anschließend der FreeRTOS Kernel gestartet.
Die einzelnen Treiber werden in den Unterkapiteln dieses Abschnittes erläutert.

## Firmware Version

Die version der Firmware ist in `main.h` als mit den define `FIRMWARE_VERSION` definiert.
Beim Veröffentlichen einer neuen version muss diese angepasst werden bevor ein *Git Tag* erstellt wird.


## Module im Überblick

Die einzelnen Firmware-Module sind hier zusammengefasst.

| Modul | Beschreibung |
|---|---|
| [Motorsteuerung]({{ '/firmware/moduluebersicht/motor_controller.html' | relative_url }}) | Motoransteuerung |
| [Encoder]({{ '/firmware/moduluebersicht/encoder.html' | relative_url }}) | Erfassung der Radbewegung |
| [IMU]({{ '/firmware/moduluebersicht/imu.html' | relative_url }}) | Inertialsensor |
| [Ultraschallsensoren]({{ '/firmware/moduluebersicht/ultraschall.html' | relative_url }}) | Abstandsmessung |
| [LED-Streifen]({{ '/firmware/moduluebersicht/led.html' | relative_url }}) | Statusanzeige |
| [Pozyx]({{ '/firmware/moduluebersicht/pozyx.html' | relative_url }}) | Lokalisierung |
| [Energiemanagement]({{ '/firmware/moduluebersicht/power_manager.html' | relative_url }}) | Energieversorgung und Schaltfunktionen |
