---
layout: default
title: ArUco-Tags
parent: Infrastruktur
nav_order: 3
---

# ArUco-Tags

ArUco-Tags sind quadratische Schwarz-Weiß-Marker zur kamerabasierten Identifikation und Positionsbestimmung. Mit der Deckenkamera können damit Mobis erkannt und bei geeigneter Kalibrierung lokalisiert werden.

## Funktionsprinzip

| Begriff | Bedeutung |
|---|---|
| Dictionary | Menge definierter Markermuster |
| Marker-ID | Nummer eines Markers innerhalb des Dictionary |
| Markergröße | Außenkante des schwarzen Quadrats in Metern |
| Eckpunkte | Vier erkannte Bildecken in Pixelkoordinaten |
| Pose | Position und Orientierung relativ zu einem Koordinatensystem |

Für die folgenden Beispiele wird `DICT_4X4_50` mit ID `0` verwendet. Die tatsächlichen IDs, Markergrößen und das Dictionary im Labor sind noch zu bestätigen.

## Python-Umgebung einrichten

Auf dem Ubuntu-PC eine separate Python-Umgebung erstellen.

```bash
sudo apt install python3-venv
python3 -m venv ~/aruco-env
source ~/aruco-env/bin/activate
python -m pip install 'opencv-contrib-python>=4.7,<5'
```

## Marker erzeugen

Datei `marker_erzeugen.py` erstellen.

```python
import cv2

dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
marker = cv2.aruco.generateImageMarker(dictionary, 0, 600)
marker = cv2.copyMakeBorder(marker, 100, 100, 100, 100,
                            cv2.BORDER_CONSTANT, value=255)
cv2.imwrite("aruco_0.png", marker)
```

```bash
python marker_erzeugen.py
```

`aruco_0.png` ausdrucken, weißen Rand erhalten und die schwarze Außenkante nachmessen. Marker plan auf dem Mobi befestigen, ohne Sensoren zu verdecken.

## Marker erkennen

Datei `marker_erkennen.py` erstellen. Zunächst mit einer lokalen Webcam testen.

```python
import cv2
import sys

source = sys.argv[1] if len(sys.argv) > 1 else '0'
cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
if not cap.isOpened():
    raise SystemExit('Kamera nicht erreichbar')

dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
detector = cv2.aruco.ArucoDetector(dictionary)
try:
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        corners, ids, _ = detector.detectMarkers(gray)
        if ids is not None:
            cv2.aruco.drawDetectedMarkers(frame, corners, ids)
        cv2.imshow('ArUco', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    cap.release()
    cv2.destroyAllWindows()
```

```bash
python marker_erkennen.py
```

**Erwartet** Der Marker wird umrahmt und seine ID angezeigt. Mit `q` beenden.

## Deckenkamera verwenden

Mit dem Labornetz verbinden und den RTSP-Zugang gemäß [Deckenkamera]({{ '/laborinfrastruktur/deckenkamera.html' | relative_url }}) prüfen. Den Kameraindex im Programm durch die RTSP-Adresse ersetzen. Zugangsdaten nicht im Repository speichern.

## Position und Orientierung bestimmen

Die Marker-Erkennung allein liefert Pixelkoordinaten, keine metrische Position.

1. Kamera mit einem Kalibriermuster kalibrieren und Kameramatrix sowie Verzerrungskoeffizienten bestimmen.
2. Tatsächliche Markergröße messen und mit `cv2.solvePnP` (für quadratische Marker beispielsweise `SOLVEPNP_IPPE_SQUARE`) die Pose aus den vier Eckpunkten bestimmen. Die Objektpunkte müssen der von OpenCV geforderten Eckpunktreihenfolge entsprechen.
3. Die Pose vom Kamerakoordinatensystem in ein vermessenes Laborkoordinatensystem transformieren. Die Höhe des Markers und dessen Versatz zur Robotermitte berücksichtigen.
4. Position und Orientierung an bekannten Referenzpunkten überprüfen.

Für eine rein ebene Positionsbestimmung kann alternativ eine Homographie aus mindestens vier geeigneten, nicht kollinearen Referenzpunkten in der Markerebene bestimmt werden. Linsenverzerrung vorher korrigieren.

Eine ROS2-Anbindung kann die ermittelte Pose beispielsweise als `geometry_msgs/msg/PoseStamped` veröffentlichen. Topic, Koordinatensystem und Zeitstempel müssen festgelegt werden. Eine fertige Anbindung im Labor ist noch nicht bestätigt.

## Funktionstest

| Test | Erwartetes Ergebnis |
|---|---|
| Marker vor Kamera halten | Richtige ID sichtbar |
| Marker verschieben | Eckpunkte ändern sich |
| Marker drehen | Erkannte Orientierung ändert sich |
| Vermessenen Referenzpunkt prüfen | Berechnete Position stimmt innerhalb der festgelegten Toleranz |

Bei fehlender Erkennung Dictionary, Beleuchtung, Kontrast, Bildschärfe und Sichtbarkeit des weißen Randes prüfen.

## Weiterführende Informationen

- [ArUco-Erkennung mit OpenCV](https://docs.opencv.org/4.x/d5/dae/tutorial_aruco_detection.html){:target="_blank" rel="noopener noreferrer"}
- [Kamerakalibrierung mit OpenCV](https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html){:target="_blank" rel="noopener noreferrer"}

## Nächster Schritt

[Virtuelles Robotiklabor]({{ '/laborinfrastruktur/robotiklabor.html' | relative_url }})
