---
layout: default
title: "e) Fahrwerke"
parent: Hardware
grand_parent: Mobi – real
nav_order: 5
---

# e) Fahrwerke

Die vier realen Mobis basieren auf den gelben Plattformen der Hangfa Discovery-Serie Q1, Q2, C2 und L1.

## Übersicht

| Modell | Räder laut Hersteller | Antrieb | Durchmesser |
|---|---|---|---|
| Q1 | 3 QL-10 Omniwheels | Einzelradantrieb | 101,6 mm |
| Q2 | 4 QMA-10 Omniwheels | Einzelradantrieb | 101,6 mm |
| C2 | 4 HSL-10 Gummiräder | Einzelradantrieb | 101,6 mm |
| L1 | Kettenfahrwerk | Zwei Antriebsmotoren laut Antriebsbeschreibung | 77 mm (Antriebsrad) |

Die Angaben beziehen sich auf die Originalplattformen. Beim L1 nennt die separate Motoranzahl-Zeile der Herstellertabelle 2/4; die tatsächliche Ausführung ist am Mobi zu prüfen.

<a href="https://www.hangfa-europe.com/en/mecanum-wheels/discovery" target="_blank" rel="noopener noreferrer">Hangfa Discovery-Serie – Originalabbildungen und technische Daten</a>

Der Hersteller führt auch den C1 auf. Dieser gehört nicht zum Mobi-Bestand.

## Discovery Q1

Drei unabhängig angetriebene QL-10 Omniwheels. Bei geeigneter Radanordnung sind Längs- und Querbewegung sowie Drehung möglich.

## Discovery Q2

Vier unabhängig angetriebene QMA-10 Omniwheels laut Hersteller. Die genaue Rollengeometrie und die aktiven Rollrichtungen sind vor Festlegung der kinematischen Matrix am Fahrzeug zu prüfen.

## Discovery C2

Vier unabhängig angetriebene, ungelenkte HSL-10 Gummiräder. Das Fahrwerk wird näherungsweise mit Skid-Steer-Kinematik beschrieben.

## Discovery L1

Kettenfahrwerk mit Skid-Steer-Kinematik. Wirksamen Antriebsradius und effektive Spurweite am Fahrzeug bestimmen.

## Kinematische Grundlagen

Die mathematischen Modelle sind unter [Antriebskinematik]({{ '/slam/antriebskinematik.html' | relative_url }}) beschrieben. Geometrieparameter und Encoder-Vorzeichen werden am jeweiligen Mobi ermittelt.

## Nächster Schritt

[Hardware-Übersicht]({{ '/mobi_hardware/mobi_hardware.html' | relative_url }})
