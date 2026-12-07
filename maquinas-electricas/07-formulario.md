# Formulario completo — Máquinas Eléctricas

> Todo en una sola hoja, ordenado por unidad, **con unidades y condiciones de validez**.
> Si tu profesor permite formulario, imprime este archivo.

---

## Constantes y conversiones

| | |
|---|---|
| $\mu_0=4\pi\times10^{-7}=1.2566\times10^{-6}$ H/m | permeabilidad del vacío |
| $1\ \text{HP}=746\ \text{W}$ | caballo de fuerza |
| $1\ \text{T}=10\,000\ \text{gauss}=1\ \text{Wb/m}^2$ | |
| $\omega=2\pi f$ | 60 Hz → 377 rad/s · 50 Hz → 314.16 rad/s |
| $\omega\ [\text{rad/s}]=\dfrac{2\pi n}{60}=0.10472\,n\ [\text{rpm}]$ | $n=9.549\,\omega$ |
| $\sqrt3=1.7321$ · $1/\sqrt3=0.5774$ · $1/\sqrt2=0.7071$ | |

---

## Módulo 0 — Fundamentos

### Fasores y potencia AC

```math
V_{rms}=\frac{V_m}{\sqrt2}\quad(\text{solo senoides puras})
```

```math
\mathbf Z_R=R\qquad \mathbf Z_L=j\omega L\qquad \mathbf Z_C=\frac{1}{j\omega C}=-\frac{j}{\omega C}
```

```math
\mathbf S=\mathbf V\mathbf I^*=P+jQ \qquad S=\sqrt{P^2+Q^2}
```

```math
P=VI\cos\varphi\ [\text{W}]\qquad Q=VI\sin\varphi\ [\text{VAR}]\qquad S=VI\ [\text{VA}]
```

```math
\text{fp}=\cos\varphi=\frac{P}{S}\qquad \varphi=\theta_V-\theta_I
```

**Corrección de factor de potencia:**

```math
Q_C=P(\tan\varphi_1-\tan\varphi_2)\qquad C=\frac{Q_C}{\omega V^2}
```

### Trifásico

| | Estrella (Y) | Delta (Δ) |
|---|---|---|
| Voltaje | $V_L=\sqrt3\,V_\phi$ | $V_L=V_\phi$ |
| Corriente | $I_L=I_\phi$ | $I_L=\sqrt3\,I_\phi$ |

```math
P_{3\phi}=\sqrt3\,V_LI_L\cos\varphi=3V_\phi I_\phi\cos\varphi
```

```math
Q_{3\phi}=\sqrt3\,V_LI_L\sin\varphi\qquad S_{3\phi}=\sqrt3\,V_LI_L
```

```math
\mathbf Z_Y=\frac{\mathbf Z_\Delta}{3}
```

**Dos wattímetros:** $P=W_1+W_2$ · $Q=\sqrt3(W_1-W_2)$ · $\tan\varphi=\sqrt3\dfrac{W_1-W_2}{W_1+W_2}$

### Magnetismo

```math
B=\mu H=\mu_r\mu_0H\qquad \Phi=BA\qquad \lambda=N\Phi
```

```math
\mathcal F=Ni\ [\text{A}\cdot\text{v}]\qquad \mathcal R=\frac{l}{\mu A}\ \left[\frac{\text{A}\cdot\text{v}}{\text{Wb}}\right]\qquad \mathcal F=\Phi\mathcal R
```

```math
e=-N\frac{d\Phi}{dt}\qquad e=BLv\qquad F=BiL
```

### Mecánica

```math
P=\tau\omega\qquad \tau=\frac{P}{\omega}=\frac{9.549\,P}{n}\qquad J\frac{d\omega}{dt}=\tau_{ind}-\tau_{carga}-B\omega
```

### Por unidad

```math
Z_{base}=\frac{V_{base}^2}{S_{base}}\qquad I_{base}=\frac{S_{base}}{\sqrt3\,V_{base,L}}\ (3\phi)
```

```math
Z_{pu,nueva}=Z_{pu,vieja}\left(\frac{V_{b,vieja}}{V_{b,nueva}}\right)^2\left(\frac{S_{b,nueva}}{S_{b,vieja}}\right)
```

---

## Unidad 1 — Circuitos magnéticos

```math
\mathcal R_{serie}=\sum\mathcal R_k\qquad \frac{1}{\mathcal R_{par}}=\sum\frac{1}{\mathcal R_k}
```

```math
\mathcal R_{entrehierro}=\frac{l_g}{\mu_0A_g}\qquad A_g\approx(a+l_g)(b+l_g)\ \ (\text{fringing})
```

**Pérdidas en el núcleo:**

```math
P_h=k_h\,f\,B_{max}^n\ (n\approx1.6)\qquad P_e=k_e\,f^2B_{max}^2t^2
```

```math
P_{\text{núcleo}}=P_h+P_e \qquad \frac{P}{f}=k_1+k_2f\ \ (\text{a }B_{max}\text{ cte, para separarlas})
```

**Inductancia y energía:**

```math
L=\frac{\lambda}{i}=\frac{N^2}{\mathcal R}\qquad W=\tfrac12Li^2\qquad w=\frac{B^2}{2\mu}\ \left[\frac{\text{J}}{\text{m}^3}\right]
```

**Fuerza y par:**

```math
F=\tfrac12i^2\frac{dL}{dx}\qquad \tau=\tfrac12i^2\frac{dL}{d\theta}\qquad F_{\text{electroimán}}=\frac{B^2A}{2\mu_0}
```

---

## Unidad 2 — Transformadores

```math
\boxed{E_{rms}=4.44\,f\,N\,\Phi_{max}=4.44\,f\,N\,B_{max}A_c}\qquad B_{max}\propto\frac{V}{f}
```

**Ideal:**

```math
a=\frac{N_1}{N_2}=\frac{V_1}{V_2}=\frac{I_2}{I_1}\qquad Z_2'=a^2Z_2\qquad V_2'=aV_2\qquad I_2'=\frac{I_2}{a}
```

**Circuito equivalente:**

```math
R_{eq}=R_1+a^2R_2\qquad X_{eq}=X_1+a^2X_2
```

**Prueba de circuito abierto (vacío)** — se hace en BT, da la rama de excitación:

```math
P_{oc}\approx P_{\text{núcleo}}\qquad R_C=\frac{V_{oc}^2}{P_{oc}}\qquad \lvert Y \rvert=\frac{I_{oc}}{V_{oc}}\qquad B_M=\sqrt{\lvert Y \rvert^2-\left(\tfrac{1}{R_C}\right)^2}\qquad X_M=\frac{1}{B_M}
```

**Prueba de cortocircuito** — se hace en AT, da la rama serie:

```math
P_{sc}\approx P_{Cu,nom}\qquad \lvert Z_{eq} \rvert=\frac{V_{sc}}{I_{sc}}\qquad R_{eq}=\frac{P_{sc}}{I_{sc}^2}\qquad X_{eq}=\sqrt{\lvert Z_{eq} \rvert^2-R_{eq}^2}
```

**Regulación de voltaje:**

```math
\mathbf V_1=\mathbf V_2'+\mathbf I_2'\mathbf Z_{eq}\qquad \text{RV}=\frac{\lvert \mathbf V_1 \rvert/a-V_{2}}{V_{2}}\times100\ \%
```

```math
\text{RV}\approx R_{pu}\cos\varphi\pm X_{pu}\sin\varphi\quad(+\text{atrasado},\ -\text{adelantado})
```

**Eficiencia:**

```math
\eta=\frac{xS\cos\varphi}{xS\cos\varphi+x^2P_{Cu,nom}+P_{\text{núcleo}}}\qquad \boxed{x_{\eta max}=\sqrt{\frac{P_{\text{núcleo}}}{P_{Cu,nom}}}}
```

**Autotransformador:**

```math
\frac{S_{IO}}{S_W}=\frac{N_{SE}+N_C}{N_{SE}}
```

**Trifásicos** ($a$ = relación **por fase**):

| Conexión | $V_{L,prim}/V_{L,sec}$ | Desfase |
|---|---|---|
| Y–Y | $a$ | 0° |
| Y–Δ | $\sqrt3\,a$ | −30° |
| Δ–Y | $a/\sqrt3$ | +30° |
| Δ–Δ | $a$ | 0° |

```math
S_{\Delta\ abierta}=0.577\,S_{\Delta\ cerrada}=0.866\,(2\,S_{unidad})
```

---

## Unidad 3 — Máquinas de CD

```math
\boxed{E_A=K\phi\omega=\frac{ZP\phi n}{60a}}\qquad \boxed{\tau_{ind}=K\phi I_A}\qquad K=\frac{ZP}{2\pi a}
```

```math
P_{conv}=E_AI_A=\tau_{ind}\,\omega\quad(\text{verificación obligatoria})
```

**Devanados:** imbricado $a=P$ · ondulado $a=2$

**Circuito del inducido:**

```math
\text{MOTOR: } V_T=E_A+I_AR_A \qquad\qquad \text{GENERADOR: } V_T=E_A-I_AR_A
```

**Motor shunt / excitación separada:**

```math
\omega=\frac{V_T-I_AR_A}{K\phi}=\frac{V_T}{K\phi}-\frac{R_A}{(K\phi)^2}\tau_{ind}\qquad I_F=\frac{V_T}{R_F}\qquad I_L=I_A+I_F
```

**Motor serie** ($\phi=cI_A$):

```math
\tau\propto I_A^2\qquad \omega\propto\frac{1}{\sqrt\tau}\qquad I_A=I_S=I_L
```

**Regulación de velocidad:**

```math
\text{RV}_n=\frac{n_{vacío}-n_{pc}}{n_{pc}}\times100\ \%
```

**Arranque:**

```math
I_{arr}=\frac{V_T}{R_A}\ (\text{sin }R_{ext})\qquad R_{total}=\frac{V_T}{I_{\text{límite}}}\qquad R_{ext}=R_{total}-R_A
```

**Cambio de velocidad a la misma curva:** $\dfrac{E_{A1}}{E_{A2}}=\dfrac{n_1}{n_2}$ (con $\phi$ cte)

**Modelo dinámico:**

```math
v=R_Ai+L_A\frac{di}{dt}+K_e\omega\qquad \tau_e=K_ti\qquad J\dot\omega=\tau_e-B\omega-\tau_L
```

```math
K_e\ [\text{V}\cdot\text{s/rad}]=K_t\ [\text{N}\cdot\text{m/A}]=\frac{9.549}{K_V\ [\text{rpm/V}]}
```

---

## Unidad 4 — Máquinas síncronas

```math
\boxed{n_s=\frac{120f}{P}}\qquad \omega_s=\frac{4\pi f}{P}\qquad \theta_{el}=\frac{P}{2}\theta_{mec}
```

```math
E_A=K\phi\omega=4.44\,f\,N_\phi\,\phi\,k_w\qquad k_w=k_dk_p
```

**Campo giratorio:** $\lvert B_{neto} \rvert=1.5\,B_M$, gira a $\omega$

**Circuito equivalente:**

```math
\text{GENERADOR: }\ \mathbf E_A=\mathbf V_\phi+(R_A+jX_s)\mathbf I_A
```

```math
\text{MOTOR: }\ \mathbf E_A=\mathbf V_\phi-(R_A+jX_s)\mathbf I_A
```

**Pruebas:**

```math
X_s=\frac{E_{A,OCC}(I_F)}{I_{A,SCC}(I_F)}\qquad Z_s=\sqrt{R_A^2+X_s^2}\qquad R_A=\frac{V_{CD}}{2I_{CD}}\ (\text{en Y})
```

```math
SCR=\frac{1}{X_{s,sat}\ [\text{p.u.}]}
```

**Potencia y par:**

```math
\boxed{P_{3\phi}=\frac{3V_\phi E_A}{X_s}\sin\delta}\qquad Q_{3\phi}=\frac{3V_\phi(E_A\cos\delta-V_\phi)}{X_s}
```

```math
P_{max}=\frac{3V_\phi E_A}{X_s}\ (\delta=90^\circ)\qquad \tau_{ind}=\frac{P_{conv}}{\omega_s}
```

**Regulación:** $\text{RV}=\dfrac{E_A-V_\phi}{V_\phi}\times100\ \%$

**Reglas de operación en bus infinito:**
| Perilla | Controla |
|---|---|
| par mecánico (turbina) | **$P$** y $\delta$ |
| corriente de campo $I_F$ | **$Q$** y $E_A$ |

| Excitación | $E_A\cos\delta$ vs $V_\phi$ | fp | La máquina… |
|---|---|---|---|
| sub | menor | atrasado | consume $Q$ |
| normal | igual | unitario | ni-ni |
| sobre | mayor | **adelantado** | **entrega $Q$** |

---

## Unidad 5 — Máquinas de inducción

```math
\boxed{s=\frac{n_s-n}{n_s}}\qquad n=n_s(1-s)\qquad \boxed{f_r=s\,f}
```

**Circuito equivalente por fase:** $R_1$, $jX_1$, $jX_M$ ∥, $jX_2'$, $R_2'/s$

```math
\frac{R_2'}{s}=R_2'+R_2'\frac{1-s}{s}\quad\left(\text{cobre del rotor}+\text{carga mecánica}\right)
```

**Impedancia de campo:**

```math
\mathbf Z_f=\frac{(jX_M)\left(\tfrac{R_2'}{s}+jX_2'\right)}{\tfrac{R_2'}{s}+j(X_M+X_2')}\qquad \mathbf Z_{tot}=R_1+jX_1+\mathbf Z_f\qquad \mathbf I_1=\frac{\mathbf V_\phi}{\mathbf Z_{tot}}
```

**Flujo de potencia:**

```math
P_{ent}=\sqrt3V_LI_L\cos\varphi \quad\to\quad P_{SCL}=3I_1^2R_1 \quad\to\quad \boxed{P_{AG}=3I_1^2\,\text{Re}(\mathbf Z_f)=3I_2'^2\frac{R_2'}{s}}
```

```math
\boxed{P_{RCL}=s\,P_{AG}}\qquad \boxed{P_{conv}=(1-s)P_{AG}}\qquad P_{sal}=P_{conv}-P_{rot}
```

```math
\boxed{\tau_{ind}=\frac{P_{AG}}{\omega_s}}\qquad \tau_{carga}=\frac{P_{sal}}{\omega}\qquad \eta_{rotor}=1-s
```

**Thévenin y par:**

```math
V_{TH}=V_\phi\frac{X_M}{\sqrt{R_1^2+(X_1+X_M)^2}}\qquad \mathbf Z_{TH}=\frac{jX_M(R_1+jX_1)}{R_1+j(X_1+X_M)}
```

```math
\tau_{ind}=\frac{3V_{TH}^2\,\dfrac{R_2'}{s}}{\omega_s\left[\left(R_{TH}+\dfrac{R_2'}{s}\right)^2+(X_{TH}+X_2')^2\right]}
```

```math
\boxed{s_{max}=\frac{R_2'}{\sqrt{R_{TH}^2+(X_{TH}+X_2')^2}}}\qquad \boxed{\tau_{max}=\frac{3V_{TH}^2}{2\omega_s\left[R_{TH}+\sqrt{R_{TH}^2+(X_{TH}+X_2')^2}\right]}}
```

> **$\tau_{max}$ NO depende de $R_2'$. $s_{max}$ SÍ.**
> **$\tau\propto V^2$** (a 80 % de voltaje → 64 % del par).

**Pruebas:**

```math
R_1=\frac{V_{CD}}{2I_{CD}}\ (\text{Y})\qquad X_1+X_M=\frac{V_{\phi,vacío}}{I_{\phi,vacío}}\qquad P_{rot}=P_{vacío}-3I^2R_1
```

```math
R_{RB}=\frac{P_{RB}}{3I^2}=R_1+R_2'\qquad X_1+X_2'=\frac{60}{f_{prueba}}\sqrt{\lvert Z_{RB} \rvert^2-R_{RB}^2}
```

Reparto NEMA: A 50/50 · **B 40/60** · C 30/70 · D 50/50

**Arranque:**
| Método | Voltaje | Par | $I_{línea}$ |
|---|---|---|---|
| DOL | 100 % | 100 % | 100 % |
| **Y-Δ** | 57.7 % | **33 %** | **33 %** |
| Autotrafo (tap $x$) | $x$ | $x^2$ | $x^2$ |
| Resistencias | $x$ | $x^2$ | $x$ |

```math
I_{arr}=\frac{(\text{HP})(\text{kVA/HP del código})\times1000}{\sqrt3\,V_L}
```

**VFD:** $\dfrac{V}{f}=$ cte debajo de $f_{nom}$ (par constante) · arriba, potencia constante

---

## Unidad 6 — Motores especiales

**Motor a pasos:**

```math
\theta_{paso}=\frac{360^\circ}{\text{pasos/rev}}=\frac{360^\circ}{m\,N_r}\qquad n\ [\text{rpm}]=\frac{60\times\text{pasos/s}}{\text{pasos/rev}}
```

**Servo RC:** 1.0 ms → −90° · 1.5 ms → 0° · 2.0 ms → +90°, periodo 20 ms

**BLDC:**

```math
n_{vacío}\approx K_V\times V\qquad K_t\ [\text{N}\cdot\text{m/A}]=\frac{9.549}{K_V\ [\text{rpm/V}]}=K_e\ [\text{V}\cdot\text{s/rad}]
```

**Selección de accionamiento:**

```math
\tau=J_{tot}\alpha+\tau_{\text{fricción}}+\tau_{proceso}+\tau_{gravedad}
```

```math
\boxed{J_{reflejada}=\frac{J_{carga}}{i^2}}\qquad \tau_{reflejado}=\frac{\tau_{carga}}{i\,\eta}\qquad i=\frac{n_{motor}}{n_{carga}}
```

```math
\boxed{\tau_{RMS}=\sqrt{\frac{\sum\tau_k^2t_k}{\sum t_k}}}\qquad \text{Relación de inercias}=\frac{J_{ref}}{J_{motor}}\ \ (\text{ideal }1\!-\!5)
```

**Leyes de afinidad (bombas y ventiladores):**

```math
Q\propto n\qquad H\propto n^2\qquad P\propto n^3
```

---

## Eficiencia (vale para TODAS las máquinas)

```math
\eta=\frac{P_{sal}}{P_{ent}}=\frac{P_{sal}}{P_{sal}+\sum P_{\text{pérdidas}}}
```

| Pérdida | ¿Varía con la carga? |
|---|---|
| Cobre ($I^2R$) | **sí**, $\propto I^2$ |
| Núcleo (histéresis + Foucault) | no (depende de $V$ y $f$) |
| Mecánicas (fricción + ventilación) | no (depende de $n$) |
| Dispersas | sí (≈ 1 % de la salida) |

> 🔑 **$\eta$ es máxima cuando las pérdidas variables = las pérdidas fijas.**

---

## Valores típicos (para verificar que tu resultado es sensato)

| Parámetro | Rango típico |
|---|---|
| $B_{max}$ en el núcleo | 1.2 – 1.7 T (satura ~1.8–2.0) |
| $\mu_r$ del acero al silicio | 2000 – 8000 (variable) |
| $Z_{eq}$ de un transformador | 2 – 10 % |
| $I_{excitación}$ de un transformador | 1 – 5 % de $I_{nom}$ |
| $\eta$ de un transformador | 97 – 99.5 % |
| $X_s$ de una máquina síncrona | **0.8 – 1.5 p.u.** |
| $\delta$ en operación normal | 15° – 30° |
| $s$ de un motor de inducción a plena carga | 1 – 5 % |
| fp de un motor de inducción | 0.80 – 0.88 |
| $\eta$ de un motor de inducción | 85 – 95 % |
| $I_{arranque}$ de un motor de inducción | 5 – 8 × $I_{nom}$ |
| $\tau_{max}/\tau_{nom}$ | 1.5 – 3.5 |
| Entrehierro de un motor | 0.3 – 1.0 mm |

---

**Anterior:** [← Unidad 6](06-motores-especiales.md) · **Siguiente:** [Problemas resueltos →](08-problemas-resueltos.md)
