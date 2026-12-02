---
layout: default
title: Antriebskinematik
parent: SLAM & Navigation
nav_order: 3
---

# Antriebskinematik

Die Antriebskinematik beschreibt den Zusammenhang zwischen Radbewegungen und Roboterbewegung. Der klassische Differentialantrieb dient als theoretisches Referenzmodell. Die tatsächlich vorhandenen Plattformen und ihre Herstellerdaten sind unter [e) Fahrwerke]({{ '/mobi_hardware/fahrwerke.html' | relative_url }}) dokumentiert.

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

Vor Anwendung der folgenden Matrix sind Rollenwinkel und aktive Rollrichtungen zu prüfen; die Formel gilt für klassische Omniwheels mit quer frei rollenden Rollen. Vier Radgleichungen ergeben eine Matrix mit vier Zeilen und drei Spalten. Bei Rang 3 kann die Bewegung über eine Ausgleichsrechnung bestimmt werden. Abweichungen zwischen gemessenen und rekonstruierten Radgeschwindigkeiten können auf Schlupf oder Modellfehler hinweisen.

### Drei Omniwheels

Drei Radgleichungen ergeben eine quadratische Matrix. Bei Rang 3 gilt $$\mathbf{v}=A^{-1}\mathbf{u}$$. Eine symmetrische Anordnung mit 120° Abstand ist ein typisches Beispiel, jedoch keine bestätigte Geometrie einer konkreten Plattform.

## Omniwheels und Mecanum-Räder

Bei klassischen Omniwheels stehen die Rollenachsen quer zur Hauptachse des Rades. Bei Mecanum-Rädern sind sie typischerweise um 45° geneigt. Die kinematische Matrix muss die tatsächliche Rollengeometrie berücksichtigen; parallele Radachsen bei Mecanum-Fahrwerken dürfen nicht mit einer klassischen Omniwheel-X-Anordnung gleichgesetzt werden. 

### Vier Mecanum-Räder

Für eine idealisierte rechteckige Plattform mit parallelen Radachsen, Rollenwinkel 45° und X-Rollenanordnung seien $$a$$ und $$b$$ die halbe Radstandslänge bzw. halbe Spurweite. Die Radreihenfolge ist vorne links, vorne rechts, hinten links, hinten rechts. Positive Raddrehung entspricht Vorwärtsfahrt.

$$
\mathbf{u}=\begin{pmatrix}1&-1&-(a+b)\\1&1&a+b\\1&1&-(a+b)\\1&-1&a+b\end{pmatrix}\mathbf{v}
$$

Die inverse Kinematik liefert die linearen Radgeschwindigkeiten; durch Division durch den jeweiligen Radradius erhält man die Winkelgeschwindigkeiten. Die Vorwärtskinematik verwendet die Pseudoinverse der Matrix. Bei anderer Rollenanordnung sind die Vorzeichen entsprechend anzupassen.

## Vergleich

| Antrieb | Seitwärtsfahrt | Modell |
|---|---|---|
| Differential | Nein | Zwei Räder |
| Kette | Nein | Skid-Steer |
| Vier ungelenkte Räder | Nein | Skid-Steer |
| Vier Omniwheels | Bei Rang 3 | Radmatrix 4 × 3 |
| Drei Omniwheels | Bei Rang 3 | Radmatrix 3 × 3 |
| Vier Mecanum-Räder | Bei Rang 3 | Radmatrix 4 × 3 |

## Modellspezifische Parameter

Radradien, Spurweite, Radpositionen, Rollrichtungen, Encoder-Vorzeichen und Übersetzungen am jeweiligen Mobi ermitteln. Die Omniwheel-Anordnung nicht mit Mecanum-Rädern gleichsetzen. Die Umrechnung der firmwareseitigen Geschwindigkeiten bleibt eine studentische Aufgabe.

## Nächster Schritt

[Odometrie]({{ '/slam/odometrie.html' | relative_url }})
