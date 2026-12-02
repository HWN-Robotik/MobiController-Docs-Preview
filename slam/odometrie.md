---
layout: default
title: Odometrie
parent: SLAM & Navigation
nav_order: 4
---

# Odometrie

Odometrie schätzt die Bewegung relativ zu einer Startpose. Das jeweilige Modell ist unter [Antriebskinematik]({{ '/slam/antriebskinematik.html' | relative_url }}) beschrieben.

## Encoderwerte umrechnen

Für Rad $$i$$ mit Radius $$r_i$$, Zählschritten pro Radumdrehung $$N_i$$ und vorzeichenbehafteter Zähleränderung $$\Delta n_i$$ gilt:

$$
\Delta s_i=2\pi r_i\frac{\Delta n_i}{N_i},\qquad u_i=\frac{\Delta s_i}{\Delta t}
$$

Getriebeübersetzung, Zählweise, Überlauf und Zeitstempel berücksichtigen. Bei Ketten den wirksamen Antriebsradius verwenden.

## Bewegung berechnen

Differentialantrieb, Ketten und ungelenkter Vierradantrieb verwenden die linke und rechte Seite. Omniwheel-Antriebe verwenden die jeweilige Radmatrix und liefern zusätzlich die Quergeschwindigkeit.

Für alle Modelle ergibt sich mit $$\theta_m=\theta_k+\omega_z\Delta t/2$$ näherungsweise:

$$
x_{k+1}=x_k+\Delta t(v_x\cos\theta_m-v_y\sin\theta_m)
$$

$$
y_{k+1}=y_k+\Delta t(v_x\sin\theta_m+v_y\cos\theta_m)
$$

$$
\theta_{k+1}=\theta_k+\omega_z\Delta t
$$

Bei nicht holonomen Antrieben gilt im idealisierten Modell $$v_y=0$$. Für Omniwheels darf die Quergeschwindigkeit nicht unterdrückt werden.

## Messfehler und Drift

Radschlupf, unterschiedliche Raddurchmesser, Quantisierung und ungenaue Geometrie verursachen Fehler. Ketten und ungelenkte Vierradantriebe benötigen insbesondere bei Drehungen eine Kalibrierung. Omniwheels reagieren zusätzlich auf Rollenreibung und ungleichmäßigen Bodenkontakt.

## ROS2-Anbindung

Die zu entwickelnde Odometrie-Node veröffentlicht `nav_msgs/msg/Odometry` beispielsweise auf `/wheel/odom`. Pose im Frame `odom`, Twist im Frame `base_link`, Zeitstempel und plausible Kovarianzen angeben. Nur eine Node darf die Transformation `odom -> base_link` veröffentlichen.

## Funktionsprüfung

```bash
ros2 topic echo /wheel/odom --once
ros2 run tf2_ros tf2_echo odom base_link
```

Geradeausfahrt, Drehung und Rückkehr zum Start zunächst in isolierter Simulation prüfen. Bei Omniwheels zusätzlich Seitwärtsfahrt prüfen. Am realen Mobi erst nach geprüfter Einheitenumrechnung und Freigabe fahren.

## Nächster Schritt

[Sensorfusion]({{ '/slam/sensorfusion.html' | relative_url }})
