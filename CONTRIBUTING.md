---
layout: default
title: Dokumentationsregeln
nav_exclude: true
---
# Dokumentationsregeln

## Struktur

- Zehn Hauptkapitel in bestehender Reihenfolge; Tutorials flach und eindeutig nummeriert.
- Kapitelübersichten mit automatisch erzeugtem Inhaltsverzeichnis; links und rechts dieselben Unterseiten. Einzelne Tutorials enthalten weder online noch im PDF ein Inhaltsverzeichnis.
- YAML-Metadaten `parent`, `grand_parent`, `nav_order` und `has_children` konsistent halten. Ausgeblendete Altseiten nicht als Kinder zuordnen.
- Dateinamen und URLs erhalten; bei Umbenennung Querverweise aktualisieren.

## Inhalt und Format

- Deutsche Überschriften ohne Doppelpunkte; kurze sachliche Texte.
- Tutorials mit Themenbereich direkt unter der Hauptüberschrift, PDF-Download, individuell formulierter Aufgabenstellung, konkreten Lernzielen, Voraussetzungen, Durchführung, Funktionsprüfung und überprüfbarem Abschnitt `## Erwartetes Ergebnis` vor dem nächsten Schritt.
- Abschluss mit `## Nächster Schritt` und einem einzelnen internen Link; Kapitelübersichten benötigen keinen zusätzlichen Weiter-Link.
- Externe Links mit `target="_blank"` und `rel="noopener noreferrer"`; interne Links mit `relative_url` im selben Tab.
- Kramdown-kompatible Mathematik mit doppelten Dollarzeichen; Inline- und Blockdarstellung im Browser prüfen.
- Theorie, technische Referenz und praktische Aufgaben trennen. Keine ungeprüften technischen Werte oder Musterlösungen für studentische Entwicklungsaufgaben.
- Herstellerabbildungen nur aus bestätigten Quellen und mit Nutzungsberechtigung verwenden.

## Technische Basis

- Ubuntu 24.04, ROS2 Jazzy, Gazebo Harmonic; MATLAB-Kompatibilität anhand der jeweiligen MathWorks-Version prüfen. Kein Simulink-Tutorial.
- Lokale Simulation: ROS_DOMAIN_ID=42, ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST, alte Static Peers und ROS_LOCALHOST_ONLY entfernen. Reale Geräte nicht in diese Domain aufnehmen.
- Historische ROS2-Versionen eindeutig kennzeichnen; Befehle nicht ungeprüft übertragen.
- Fahrtests erst nach Prüfung der Einheitenumrechnung und in abgesicherter Umgebung.

## Freigabe

- YAML, Links, Bilder, Formeln und Navigation prüfen; Jekyll lokal bauen und Browserdarstellung kontrollieren.
- Praktische Tests separat dokumentieren. Nicht getestete Anleitungen nicht als validiert bezeichnen.
- Tutorial-PDFs nach Änderungen neu erzeugen. Preview vor offizieller Freigabe prüfen.

## PDF-Erstellung

Markdown bleibt die verbindliche Quelle. Der Pages-Workflow erzeugt vor dem Jekyll-Build alle 22 PDFs und das ZIP neu. Lokal unter Ubuntu: `sudo apt install pandoc texlive-xetex texlive-latex-extra fonts-dejavu python3-yaml` und `python3 scripts/build_tutorial_pdfs.py`. Bei neuen Tutorials die erwartete Nummerierung und Downloadlinks im Generator bzw. in den Seiten aktualisieren.
