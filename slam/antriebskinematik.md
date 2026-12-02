---
layout: default
title: Antriebskinematik
parent: SLAM & Navigation
nav_order: 3
---

# Antriebskinematik

Die vier realen Mobi-Varianten besitzen Ketten, vier ungelenkte Räder, vier Omniwheels oder drei Omniwheels. Der klassische Differentialantrieb dient als zusätzliches Referenzmodell.

## Koordinaten und Größen

Im Roboterkoordinatensystem zeigt x nach vorne, y nach links und die positive Drehung um z gegen den Uhrzeigersinn. Alle Berechnungen verwenden SI-Einheiten.

$$
\mathbf{v}=(v_x,v_y,\omega_z)^T
$$

Vorwärtskinematik berechnet die Roboterbewegung aus den Radgeschwindigkeiten. Inverse Kinematik berechnet die erforderlichen Radgeschwindigkeiten aus der gewünschten Roboterbewegung.

## Differentialantrieb

Zwei unabhängig angetriebene Räder mit Radius $$r$$ und Spurweite $$b$$.

```text
          x ↑
 links  [O]───[O] rechts
          ← y
```

Mit vorzeichenbehafteten Winkelgeschwindigkeiten $$\dot\phi_L,\dot\phi_R$$ gilt:

$$
v_x=\frac{r}{2}(\dot\phi_R+\dot\phi_L),\quad v_y=0,\quad \omega_z=\frac{r}{b}(\dot\phi_R-\dot\phi_L)
$$

Inverse Kinematik:

$$
\dot\phi_L=\frac{v_x-b\omega_z/2}{r},\qquad \dot\phi_R=\frac{v_x+b\omega_z/2}{r}
$$

## Kettenantrieb

```text
          x ↑
        ║     ║
        ║     ║
        ║     ║
```

Mit den linearen Kettengeschwindigkeiten $$u_L,u_R$$ und der effektiven Spurweite $$b_e$$ gilt näherungsweise:

$$
v_x=(u_R+u_L)/2,\qquad \omega_z=(u_R-u_L)/b_e
$$

Inverse Kinematik: $$u_L=v_x-b_e\omega_z/2$$, $$u_R=v_x+b_e\omega_z/2$$. Die Kettengeschwindigkeit ergibt sich aus der Drehzahl und dem wirksamen Teilkreisradius des Antriebsrads. Seitlicher Schlupf bei Drehungen erfordert eine experimentelle Kalibrierung.

## Ungelenkter Vierradantrieb

```text
          x ↑
        O     O
        O     O
```

Die beiden Radgeschwindigkeiten jeder Seite werden gemittelt:

$$
u_L=(u_{LV}+u_{LH})/2,\qquad u_R=(u_{RV}+u_{RH})/2
$$

Die Vorwärts- und inverse Kinematik entsprechen näherungsweise dem Kettenantrieb. Bei der inversen Kinematik erhalten beide Räder einer Seite denselben linearen Sollwert. Seitlicher Schlupf und unterschiedliche Radlasten begrenzen die Genauigkeit.

## Omnidirektionale Antriebe

Für Rad $$i$$ seien $$(x_i,y_i)$$ seine Position relativ zu `base_link`, $$\alpha_i$$ die Richtung seiner aktiven Rollbewegung relativ zur x-Achse und $$r_i$$ der Radius. Die passive Rollenrichtung wird idealisiert als frei beweglich angenommen.

$$
r_i\dot\phi_i=\cos\alpha_i\,v_x+\sin\alpha_i\,v_y+(-y_i\cos\alpha_i+x_i\sin\alpha_i)\omega_z
$$

Mit einer Zeile pro Rad entsteht die Matrix $$A$$ und der Vektor $$\mathbf{u}$$ der linearen Radgeschwindigkeiten:

$$
\mathbf{u}=A\mathbf{v},\qquad \mathbf{v}=A^+\mathbf{u}
$$

Die inverse Kinematik verwendet $$A$$; die Vorwärtskinematik verwendet die Pseudoinverse $$A^+$$. Voraussetzung ist Rang 3.

### Vier Omniwheels

Vier Radgleichungen ergeben eine Matrix mit vier Zeilen und drei Spalten. Bei Rang 3 kann die Bewegung über eine Ausgleichsrechnung bestimmt werden. Abweichungen zwischen gemessenen und rekonstruierten Radgeschwindigkeiten können auf Schlupf oder Modellfehler hinweisen.

### Drei Omniwheels

Drei Radgleichungen ergeben eine quadratische Matrix. Bei Rang 3 gilt $$\mathbf{v}=A^{-1}\mathbf{u}$$. Eine symmetrische Anordnung mit 120° Abstand ist ein typisches Beispiel, jedoch keine bestätigte Geometrie unseres Mobi.

## Vergleich

| Antrieb | Seitwärtsfahrt | Modell |
|---|---|---|
| Differential | Nein | Zwei Räder |
| Kette | Nein | Skid-Steer |
| Vier ungelenkte Räder | Nein | Skid-Steer |
| Vier Omniwheels | Bei Rang 3 | Radmatrix 4 × 3 |
| Drei Omniwheels | Bei Rang 3 | Radmatrix 3 × 3 |

## Modellspezifische Parameter

Radradien, Spurweite, Radpositionen, Rollrichtungen, Encoder-Vorzeichen und Übersetzungen am jeweiligen Mobi ermitteln. Die Omniwheel-Anordnung nicht mit Mecanum-Rädern gleichsetzen. Die Umrechnung der firmwareseitigen Geschwindigkeiten bleibt eine studentische Aufgabe.

## Nächster Schritt

[Odometrie]({{ '/slam/odometrie.html' | relative_url }})
