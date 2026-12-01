---
layout: default
title: "b) Aktoren"
parent: Hardware
grand_parent: Mobi – real
nav_order: 2
---

# b) Aktoren

## Getriebemotor

Die Motoren besitzen Encoder. Der STM32 wertet die Encodersignale zur Erfassung der Radbewegung aus.

| Kennwert | Dokumentierter Wert |
| --- | --- |
| Impulse pro Motorumdrehung | 12 |
| Übersetzung | 1:64 |
| Impulse pro Radumdrehung | 768 |
| Raddrehzahl | 120 U/min |

**Noch zu prüfen** Ob die Impulszahlen alle Signalflanken einer Quadraturauswertung berücksichtigen.

[Motorinformationen](https://electrotekmega.com/producto/motor-reductor-faulhaber/){:target="_blank" rel="noopener noreferrer"}

## CAN-Transceiver

**Komponente** SN65HVD231. Dient als Schnittstelle zur CAN-Kommunikation. Die konkrete Anbindung ist noch nicht dokumentiert.

[Datenblatt SN65HVD231](https://www.ti.com/lit/ds/symlink/sn65hvd231.pdf){:target="_blank" rel="noopener noreferrer"}

## LED-Streifen

**Komponente** SK6812. Wird zur Statusanzeige eingesetzt. Ansteuerung und Signalisierung sind noch nicht näher dokumentiert.

[Produktinformationen SK6812](https://www.btf-lighting.com/collections/sk6812-rgbw){:target="_blank" rel="noopener noreferrer"}

## Nächster Schritt

[c) Sensoren]({{ '/mobi_hardware/sensoren.html' | relative_url }})
