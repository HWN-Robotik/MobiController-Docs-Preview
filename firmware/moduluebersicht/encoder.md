---
layout: default
title: Encoder
nav_exclude: true
---

# Encoder
{: .no_toc }

## Inhalt
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Einleitung

Der Mobi hat je nach Antrieb zwei oder vier Motoren/Encoder.
Diese liefern zwei Signale wie auf dem Bild zu sehen.

![Encoder Signal]({{ '/assets/imgs/firmware/encoder.png' | relative_url }})

## Funktionsweise

Das *A* Signal der Encoder löst ein externes Interrupt (`HAL_GPIO_EXTI_Callback` in `interrupts.c`) mit aus.
Entsprechend des Pins, wird der Interrupt handler in `encoders.{c,h}` aufgerufen.
Dieser liest das *B* Signal aus und ändert den Zähler entsprechend der Drehrichtung.
