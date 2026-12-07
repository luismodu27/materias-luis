# Formulario completo — Análisis de Fluidos

[⬅ Índice](./README.md)

> **Hoja de fórmulas para examen.** Todo el curso en un solo archivo.
> Imprímela a doble cara. Los símbolos están definidos al final.

---

## 0. Constantes y valores de referencia

```
g = 9.81 m/s²                        P_atm,estándar = 101.325 kPa
R_universal = 8314 J/(kmol·K)        R_aire = 287 J/(kg·K)
k_aire = 1.40                        c_aire(20 °C) = 343 m/s

AGUA a 20 °C:  ρ = 998 kg/m³    γ = 9790 N/m³    μ = 1.00×10⁻³ Pa·s
               ν = 1.00×10⁻⁶ m²/s   σ = 0.0728 N/m   P_v = 2.34 kPa
               E_v = 2.2 GPa        c = 1484 m/s

AIRE a 20 °C, 1 atm:  ρ = 1.204 kg/m³   μ = 1.82×10⁻⁵ Pa·s
                      ν = 1.51×10⁻⁵ m²/s

MERCURIO:  ρ = 13 560 kg/m³   γ = 133 000 N/m³   SG = 13.56
```

---

## 1. Propiedades de los fluidos

```
Densidad                ρ = m/V                          [kg/m³]
Peso específico         γ = ρ g                          [N/m³]
Volumen específico      v = 1/ρ                          [m³/kg]
Densidad relativa       SG = ρ/ρ_agua@4°C = ρ/1000       [—]

Gas ideal               P = ρ R T          (P y T ABSOLUTAS)
                        R = R_u/M

Módulo volumétrico      E_v = −dP/(dV/V) = dP/(dρ/ρ)     [Pa]
Velocidad del sonido    c = √(E_v/ρ) = √(k R T)          [m/s]
Número de Mach          Ma = V/c            Ma < 0.3 → incompresible

Viscosidad de Newton    τ = μ (du/dy)                    [Pa]
Viscosidad cinemática   ν = μ/ρ                          [m²/s]
Ley de potencia         τ = K (du/dy)ⁿ     n<1 pseudoplástico, n>1 dilatante
Bingham                 τ = τ₀ + μ_p (du/dy)

Par en cojinete         T = 2π μ ω R³ L/h
Potencia disipada       Ẇ = 2π μ ω² R³ L/h
Par en disco            T = π μ ω R⁴/(2h)

Tensión superficial     σ                                [N/m]
  Gota                  ΔP = 2σ/R
  Pompa de jabón        ΔP = 4σ/R
  Chorro cilíndrico     ΔP = σ/R
Ascenso capilar         h = 2σ cos θ/(ρ g R) = 4σ cos θ/(ρ g D)
```

---

## 2. Estática de fluidos

```
Ecuación fundamental    dP/dz = −ρ g       (z hacia arriba)
Presión a profundidad   P = P₀ + ρ g h = P₀ + γ h
Carga de presión        h = P/γ                          [m]

Escalas                 P_abs = P_atm + P_man
                        P_abs = P_atm − P_vacío

Atmósfera isotérmica    P = P₀ e^(−g z/(R T))
Atmósfera estándar      P = 101.325 (1 − 2.2557×10⁻⁵ z)^5.2559   [kPa]

MANOMETRÍA
  P_inicio ± Σ ρᵢ g hᵢ = P_final        (bajas SUMAS, subes RESTAS)
  Diferencial:  P₁ − P₂ = (ρ_m − ρ_f) g h
  Inclinado:    P = ρ g L sen θ

PRENSA HIDRÁULICA
  F₂ = F₁ (A₂/A₁)          d₂ = d₁ (A₁/A₂)          W₁ = W₂

SUPERFICIE PLANA SUMERGIDA
  F_R = P_C A = ρ g h_C A                (h_C = profundidad VERTICAL del centroide)
  y_CP = y_C + I_xx,C/(y_C A)            (y a lo largo del PLANO)
  x_CP = x_C + I_xy,C/(y_C A)            (I_xy = 0 si hay simetría vertical)
  h = y sen θ

  Rectángulo vertical desde la superficie (ancho b, alto H):
     F_R = ρ g b H²/2      aplicada a 2H/3 de la superficie (H/3 del fondo)

SUPERFICIE CURVA
  F_H = ρ g h_C,proy A_proyección_vertical
  F_V = ρ g V_volumen_encima     (real o imaginario; apunta del fluido a la sup.)
  F_R = √(F_H² + F_V²)           α = arctan(F_V/F_H)
  Arco circular → la resultante pasa por el centro

FLOTACIÓN
  F_B = ρ_fluido g V_desplazado
  V_sumergido/V_total = ρ_cuerpo/ρ_fluido
  W_aparente = (ρ_c − ρ_f) g V
  Estabilidad:  GM = I₀/V_sumergido − BG          GM > 0 → estable
  Sumergido total: estable si G está debajo de B

CUERPO RÍGIDO
  Aceleración lineal:   tan θ = a_x/(g + a_z)
                        P₂ − P₁ = −ρ a_x Δx − ρ(g + a_z) Δz
  Rotación:             z = z₀ + ω² r²/(2g)
                        P = P₀ − ρ g(z − z₀) + ρ ω² r²/2
                        h_paraboloide = ω²R²/(2g);  centro baja h/2, borde sube h/2
```

### Propiedades geométricas

| Figura | `A` | `ȳ` (desde base) | `I_xx,C` |
|---|---|---|---|
| Rectángulo `b×h` | `bh` | `h/2` | `bh³/12` |
| Triángulo `b×h` | `bh/2` | `h/3` | `bh³/36` |
| Círculo `R` | `πR²` | centro | `πR⁴/4` |
| Semicírculo `R` | `πR²/2` | `4R/(3π)` | `0.10976 R⁴` |
| Elipse `a`(h)×`b`(v) | `πab` | centro | `πab³/4` |

---

## 3. Cinemática y ecuaciones fundamentales

```
CINEMÁTICA
  Campo de velocidad     V = u î + v ĵ + w k̂
  Línea de corriente     dx/u = dy/v = dz/w
  Derivada material      D/Dt = ∂/∂t + (V·∇)
  Aceleración            a = ∂V/∂t + (V·∇)V      (local + convectiva)
    a_x = ∂u/∂t + u∂u/∂x + v∂u/∂y + w∂u/∂z
  Divergencia            ∇·V = ∂u/∂x + ∂v/∂y + ∂w/∂z      = 0 → incompresible
  Vorticidad             ω = ∇×V                          = 0 → irrotacional
    ω_z = ∂v/∂x − ∂u/∂y

TEOREMA DE TRANSPORTE DE REYNOLDS
  dB_sist/dt = d/dt ∫_VC βρ dV + ∫_SC βρ(V_r·n) dA        β = B/m

CONTINUIDAD
  ∂ρ/∂t + ∇·(ρV) = 0                    (diferencial)
  Σ ṁ_entra = Σ ṁ_sale                   (permanente)
  A₁V₁ = A₂V₂     Q = A V     ṁ = ρ A V  (permanente incompresible)
  V₂/V₁ = (D₁/D₂)²

VACIADO DE TANQUE
  t = (A_t/(C_d A_o)) · (2/√(2g)) · (√h₁ − √h₂)

BERNOULLI  (permanente, incompresible, sin fricción, sin máquinas, misma línea
            de corriente — o irrotacional en todo el campo)
  P + ½ρV² + ρgz = cte                              [Pa]
  P/γ + V²/2g + z = H = cte                          [m]
  P₁/γ + V₁²/2g + z₁ = P₂/γ + V₂²/2g + z₂

  Presión de estancamiento   P₀ = P + ½ρV²

ECUACIÓN GENERAL DE LA ENERGÍA
  P₁/γ + α₁V₁²/2g + z₁ + h_b = P₂/γ + α₂V₂²/2g + z₂ + h_t + h_L
  α = 2 (laminar), ≈1.05 (turbulento)

POTENCIA
  Ẇ_hidráulica = γ Q h            Ẇ_eje = γ Q h/η_bomba
  Ẇ_eléctrica = Ẇ_eje/η_motor     Turbina: Ẇ_eje = η_t γ Q h

LE y LGH
  LE  = P/γ + V²/2g + z      (energía total, siempre baja con la fricción)
  LGH = P/γ + z              (lo que mide un piezómetro)
  Separación = V²/2g;  LGH bajo el tubo → presión negativa → cavitación

APLICACIONES DE BERNOULLI
  Torricelli    V = √(2gh)               Q = C_d A₀ √(2gh)
  Pitot         V = √(2(P₀−P)/ρ)
  Venturi       Q = C_d A₂ √(2ΔP/(ρ(1−β⁴)))        β = D₂/D₁
  Sifón         V = √(2g Δz)

CANTIDAD DE MOVIMIENTO  (¡VECTORIAL!)
  ΣF = d/dt∫_VC ρV dV + ∫_SC ρV(V_r·n)dA
  ΣF_x = Σ(ṁ V_x)_sale − Σ(ṁ V_x)_entra
  ΣF_y = Σ(ṁ V_y)_sale − Σ(ṁ V_y)_entra
  β = 1.33 (laminar), ≈1.02 (turbulento)
  Fuerzas: presión (P_MANOMÉTRICA × A), peso, reacciones de anclaje

  Placa plana fija       F = ρ A V² = ṁ V
  Placa plana móvil      F = ρ A (V−u)²      Ẇ_max en u = V/3
  Álabe curvo (θ)        F_x = ρ A V²(1 − cos θ);  θ=180° → F = 2ρAV²
  Cohete                 F = ṁ V_salida
  Turborreactor          F = ṁ(V_sal − V_ent)

MOMENTO DE MOMENTUM
  ΣM = Σ(ṁ r V_t)_sale − Σ(ṁ r V_t)_entra
  T_eje = ṁ(r₂V_t2 − r₁V_t1)         Ẇ = ω T = ṁ(U₂V_t2 − U₁V_t1)
```

---

## 4. Análisis dimensional y semejanza

```
DIMENSIONES FUNDAMENTALES:  M, L, T, Θ

TEOREMA PI DE BUCKINGHAM
  j = n − k grupos Π
  Π_i = (rep₁)^a (rep₂)^b (rep₃)^c (var_i)     → exponentes de M,L,T = 0

NÚMEROS ADIMENSIONALES
  Reynolds       Re = ρVL/μ = VL/ν              Inercia/Viscosa
  Euler          Eu = ΔP/(ρV²)                  Presión/Inercia
  Froude         Fr = V/√(gL)                   Inercia/Gravedad
  Weber          We = ρV²L/σ                    Inercia/Tensión superficial
  Mach           Ma = V/c                       Inercia/Elástica
  Strouhal       St = f L/V                     ≈0.21 (cilindro)
  Cavitación     σ_c = (P − P_v)/(½ρV²)
  Arrastre       C_D = F_D/(½ρV²A)
  Sustentación   C_L = F_L/(½ρV²A)
  Fricción       C_f = τ_w/(½ρV²)
  Potencia       Po = Ẇ/(ρN³D⁵)
  Caudal         C_Q = Q/(N D³)
  Carga          C_H = g H/(N²D²)

SEMEJANZA
  Geométrica → cinemática → dinámica (igualar los Π relevantes)
  Con Re:  V_m = V_p (L_p/L_m)(ν_m/ν_p)
  Con Fr:  V_m = V_p √(L_m/L_p)
  Fuerzas: F_p/F_m = (ρ_p/ρ_m)(V_p/V_m)²(L_p/L_m)²

LEYES DE AFINIDAD (turbomáquinas)
  Q ∝ N D³        H ∝ N²D²        Ẇ ∝ ρ N³D⁵        NPSH_r ∝ N²
  Misma bomba:  Q ∝ N,  H ∝ N²,  Ẇ ∝ N³

VELOCIDAD ESPECÍFICA
  N_s = ω√Q/(gH)^(3/4)        radial <1< mixto <3< axial
```

---

## 5. Flujo en tuberías

```
RÉGIMEN
  Re = ρVD/μ = VD/ν = 4Q/(πDν)
  Re < 2300 laminar | 2300–4000 transición | Re > 4000 turbulento

LONGITUD DE ENTRADA
  Laminar     L_e/D = 0.05 Re
  Turbulento  L_e/D = 1.359 Re^(1/4) ≈ 10

LAMINAR (exacto)
  u(r) = 2V[1 − (r/R)²]              u_max = 2V
  Q = π D⁴ ΔP/(128 μ L)              (Hagen–Poiseuille)
  ΔP = 32 μ L V/D²                   h_L = 32 μ L V/(ρ g D²)
  f = 64/Re                          τ_w = 8μV/D
  Inclinado: Q = πD⁴(ΔP − ρgL senθ)/(128μL)
  Placas paralelas: Q = ΔP h³b/(12μL),  f = 96/Re,  D_h = 2h

PÉRDIDAS
  Mayores (Darcy–Weisbach)   h_L = f (L/D) V²/2g          ΔP = f(L/D)(ρV²/2)
  Menores                    h_L = K_L V²/2g
  Longitud equivalente       L_eq = K_L D/f
  Total                      h_L = [f L/D + Σ K_L] V²/2g

FACTOR DE FRICCIÓN
  Colebrook       1/√f = −2 log₁₀[ ε/(3.7D) + 2.51/(Re√f) ]
  Haaland         1/√f = −1.8 log₁₀[ (ε/(3.7D))^1.11 + 6.9/Re ]
  Swamee–Jain     f = 0.25/{log₁₀[ ε/(3.7D) + 5.74/Re^0.9 ]}²
  Zona rugosa     f = [−2 log₁₀(ε/(3.7D))]⁻²
  Blasius (liso)  f = 0.316 Re^(−1/4)        4000 < Re < 10⁵

  Iteración de punto fijo:
     f_{n+1} = [−2 log₁₀(ε/(3.7D) + 2.51/(Re√f_n))]^(−2)      f₀ = 0.02

NO CIRCULAR
  D_h = 4A/P        (P = perímetro mojado)
  Rectángulo a×b: D_h = 2ab/(a+b)  |  Anular: D_h = D_ext − D_int
  Canal: R_h = A/P = D_h/4

SISTEMAS
  Serie:     Q igual,   h_L se suman
  Paralelo:  h_L igual, Q se suman
  Resistencia:  h_L = K Q²,   K = [f L/D + ΣK_L]·8/(π² g D⁴)

HARDY CROSS
  ΔQ = −Σ h_L/(n Σ|h_L/Q|)       n = 2 (Darcy), 1.85 (Hazen–Williams)

HAZEN–WILLIAMS (solo agua)
  h_L = 10.67 L Q^1.852/(C^1.852 D^4.87)

GOLPE DE ARIETE
  ΔP = ρ c ΔV          Δh = c ΔV/g          t_crítico = 2L/c
  c ≈ 1200–1400 m/s (acero), 300–500 m/s (PVC)
```

### Rugosidades `ε` [mm]

| Material | `ε` | Material | `ε` |
|---|---|---|---|
| PVC, vidrio, cobre | 0 (liso) | Hierro fundido nuevo | 0.26 |
| Acero inoxidable | 0.002 | Hierro fundido asfaltado | 0.12 |
| Acero comercial | 0.045 | Concreto liso→rugoso | 0.3–3.0 |
| Acero galvanizado | 0.15 | Corrugado | 3–10 |

### Coeficientes `K_L`

| Accesorio | `K_L` | Accesorio | `K_L` |
|---|---|---|---|
| Entrada borde agudo | 0.5 | Válvula globo abierta | 10 |
| Entrada redondeada | 0.03 | Válvula compuerta abierta | 0.2 |
| Salida (a depósito) | 1.0 | Válvula bola abierta | 0.05 |
| Codo 90° roscado | 0.9 | Válvula check | 2 |
| Codo 90° radio largo | 0.2–0.3 | Válvula de pie c/filtro | 15 |
| Codo 45° | 0.4 | Te, paso recto | 0.2 |
| Expansión brusca | `(1−A₁/A₂)²` | Te, por la rama | 1.0 |

---

## 6. Flujo externo

```
CAPA LÍMITE — PLACA PLANA
  Re_x = V∞ x/ν             Transición: Re_x ≈ 5×10⁵

  LAMINAR (Blasius)
    δ/x = 4.91/√Re_x        δ*/x = 1.72/√Re_x       θ/x = 0.664/√Re_x
    C_f,x = 0.664/√Re_x     C_D = 1.328/√Re_L

  TURBULENTA
    δ/x = 0.38/Re_x^(1/5)   C_f,x = 0.059/Re_x^(1/5)
    C_D = 0.074/Re_L^(1/5)
    Con transición: C_D = 0.074/Re_L^0.2 − 1742/Re_L

FUERZAS
  F_D = C_D (½ρV²) A        F_L = C_L (½ρV²) A        τ_w = C_f(½ρV²)
  A = frontal (cuerpos romos) | mojada (placas) | en planta (alas)
  Potencia: Ẇ = F_D V = C_D(½ρV³)A          ← crece con V³

ESFERA
  Re<1 (Stokes)   C_D = 24/Re          F_D = 3πμVD
  10³<Re<2×10⁵    C_D ≈ 0.5
  Re>4×10⁵        C_D ≈ 0.2            (crisis del arrastre)
  V_terminal = √(4 g D(ρ_s − ρ_f)/(3 C_D ρ_f))
  Stokes:  V_t = g D²(ρ_s − ρ_f)/(18 μ)

VALORES DE C_D (área frontal, Re>10⁴)
  Cilindro 1.2 | Esfera 0.5 | Cubo 1.05 | Placa ⟂ 1.1–2.0
  Auto moderno 0.30 | Camión 0.7 | Paracaídas 1.3 | Persona 1.1

PERFILES
  C_L ≈ 2π α  (α en rad)         Stall en α ≈ 15°
  C_D,inducido = C_L²/(π AR e)   AR = b²/A       e = 0.7–0.95
  Kutta–Joukowski: F_L' = ρ V Γ

VÓRTICES
  f = St V/D          St ≈ 0.21  (300 < Re < 2×10⁵)
```

---

## 7. Turbomaquinaria

```
POTENCIA
  Ẇ_hidráulica = γ Q H         Ẇ_eje = γ Q H/η        Ẇ_eléctrica = Ẇ_eje/η_motor
  Turbina: Ẇ_eje = η_t γ Q H

EULER
  H_teórica = (U₂V_t2 − U₁V_t1)/g        U = ω r
  Sin prerrotación: H = U₂V_t2/g
  V_t2 = U₂ − V_m2/tan β₂        V_m2 = Q/(π D₂ b₂)
  H = U₂²/g − U₂Q/(g π D₂ b₂ tan β₂)     ← recta H-Q

CURVA DEL SISTEMA
  H_sis = H_estática + K Q²
  H_estática = Δz + ΔP/γ
  K = [f L/D + ΣK_L]·8/(π² g D⁴)
  Punto de operación = intersección con la curva de la bomba

SERIE / PARALELO
  Serie:    Q igual, se suman las H (suma vertical)
  Paralelo: H igual, se suman las Q (suma horizontal)

NPSH
  NPSH_a = P_atm/γ ± z_s − h_L,succión − P_v/γ         (¡todo ABSOLUTO!)
  z_s: + si el tanque está ARRIBA, − si está ABAJO
  Requisito: NPSH_a > NPSH_r + 0.5 m

AFINIDAD
  Misma bomba:  Q ∝ N,  H ∝ N²,  Ẇ ∝ N³,  NPSH_r ∝ N²
  Semejantes:   Q ∝ ND³,  H ∝ N²D²,  Ẇ ∝ ρN³D⁵
  Recorte impulsor: Q ∝ D, H ∝ D², Ẇ ∝ D³

VELOCIDAD ESPECÍFICA
  N_s = ω√Q/(gH)^(3/4)       radial < 1 < mixto < 3 < axial

DESPLAZAMIENTO POSITIVO
  Q = V_desp × N × η_vol
  T = ΔP V_desp/(2π η_mec)
  Ẇ = ΔP Q/η_total

TURBINA PELTON
  V_j = C_v√(2gH)      C_v ≈ 0.98
  U_óptima = V_j/2
  Ẇ = ρQ(V_j − U)(1 − cos β)U        β ≈ 165°

VENTILADORES
  P_total = P_estática + ½ρV²
  Ẇ = Q ΔP_t/η                       [W, con Q en m³/s y ΔP en Pa]
```

---

## 8. Instrumentación

```
MEDIDORES DE ΔP
  Q = C_d A₂ √(2ΔP/(ρ(1 − β⁴)))       β = d/D
  C_d: venturi 0.98 | tobera 0.96 | orificio 0.61

PITOT           V = √(2(P₀ − P)/ρ)
TURBINA         Q = f/K              (K = pulsos/L)
ELECTROMAGNÉT.  E = B D V
VÓRTICE         V = f D/St
CORIOLIS        ṁ ∝ torsión

VERTEDORES
  Rectangular:  Q = (2/3) C_d b √(2g) H^(3/2)
  Triangular:   Q = (8/15) C_d √(2g) tan(θ/2) H^(5/2)

SEÑAL 4–20 mA
  X = X_min + (I − 4)(X_max − X_min)/16
  Con R = 250 Ω → 1–5 V

RESOLUCIÓN ADC
  Δ = Rango/2ⁿ

INCERTIDUMBRE  (y = k x₁^a x₂^b)
  (u_y/y)² = (a·u₁/x₁)² + (b·u₂/x₂)²
```

---

## 9. Potencia fluida

```
CILINDRO
  A_pistón = πD²/4              A_anular = π(D² − d²)/4
  F = P A          v = Q/A          Ẇ = P Q = F v
  Relación de áreas φ = A_p/A_a
  Q_retorno,extensión = Q_entrada/φ
  Q_retorno,retracción = Q_entrada × φ

MOTOR HIDRÁULICO
  N = Q η_vol/V_desp            T = ΔP V_desp η_mec/(2π)

VÁLVULA
  Q = K_v √(ΔP/SG)   [m³/h, bar]      Q = C_v √(ΔP/SG)   [gpm, psi]
  C_v = 1.156 K_v
  Calor generado:  Q̇ = ΔP × Q

NEUMÁTICA
  Relación de compresión = P_abs/P_atm
  V_normal por ciclo = (A_p + A_a) × carrera × P_abs/P_atm
  Q_N = V_N × ciclos/min             [Nl/min]

RIGIDEZ HIDRÁULICA
  k = E_v A²/V              ω_n = √(k/m)
```

---

## 10. Conversiones

```
PRESIÓN
1 atm = 101.325 kPa = 1.01325 bar = 760 mmHg = 14.696 psi = 10.33 m.c.a.
1 bar = 100 kPa = 14.5 psi = 1.02 kgf/cm²
1 psi = 6.895 kPa          1 kgf/cm² = 98.07 kPa
1 m.c.a. = 9.81 kPa        1 mmHg = 133.3 Pa

CAUDAL
1 m³/s = 1000 L/s = 3600 m³/h = 15 850 gpm = 35.31 ft³/s
1 L/s = 3.6 m³/h = 15.85 gpm
1 gpm = 0.06309 L/s = 6.309×10⁻⁵ m³/s
1 CFM = 0.4719 L/s = 1.699 m³/h

VISCOSIDAD
1 Pa·s = 10 poise = 1000 cP        1 cP = 10⁻³ Pa·s
1 m²/s = 10⁴ St = 10⁶ cSt          1 cSt = 10⁻⁶ m²/s

POTENCIA
1 HP = 745.7 W = 0.7457 kW         1 kW = 1.341 HP
1 CV = 735.5 W                     1 BTU/h = 0.2931 W

FUERZA / MASA / LONGITUD
1 kgf = 9.81 N     1 lbf = 4.448 N     1 slug = 14.59 kg
1 in = 25.4 mm     1 ft = 0.3048 m     1 gal(US) = 3.785 L

TEMPERATURA
K = °C + 273.15        °F = 1.8 °C + 32        R = °F + 459.67
```

---

## 11. Nomenclatura

| Símbolo | Significado | Unidad SI |
|---|---|---|
| `A` | Área | m² |
| `a` | Aceleración | m/s² |
| `b` | Ancho | m |
| `C_d` | Coeficiente de descarga | — |
| `C_D`, `C_L` | Coef. de arrastre, sustentación | — |
| `c` | Velocidad del sonido | m/s |
| `D`, `d` | Diámetro | m |
| `D_h` | Diámetro hidráulico | m |
| `E_v` | Módulo volumétrico | Pa |
| `F` | Fuerza | N |
| `f` | Factor de fricción (Darcy) | — |
| `g` | Gravedad = 9.81 | m/s² |
| `H`, `h` | Carga, altura, profundidad | m |
| `h_L` | Pérdida de carga | m |
| `I` | Momento de inercia de área | m⁴ |
| `K_L` | Coef. de pérdida menor | — |
| `L` | Longitud | m |
| `ṁ` | Flujo másico | kg/s |
| `N` | Velocidad de giro | rpm o rev/s |
| `n` | Normal unitaria exterior | — |
| `P` | Presión | Pa |
| `P_v` | Presión de vapor | Pa |
| `Q` | Caudal | m³/s |
| `R` | Constante del gas / radio | J/(kg·K) / m |
| `Re` | Número de Reynolds | — |
| `T` | Temperatura / par | K / N·m |
| `t` | Tiempo | s |
| `U` | Velocidad tangencial `ωr` | m/s |
| `u,v,w` | Componentes de velocidad | m/s |
| `V` | Velocidad (promedio) | m/s |
| `V_t` | Componente tangencial | m/s |
| `W`, `Ẇ` | Trabajo, potencia | J, W |
| `z` | Elevación | m |
| `α` | Factor de corrección de energía cinética | — |
| `β` | Factor de momentum / relación `d/D` | — |
| `γ` | Peso específico `ρg` | N/m³ |
| `δ` | Espesor de capa límite | m |
| `ε` | Rugosidad absoluta | m |
| `η` | Eficiencia | — |
| `θ` | Ángulo | rad o ° |
| `μ` | Viscosidad dinámica | Pa·s |
| `ν` | Viscosidad cinemática | m²/s |
| `ρ` | Densidad | kg/m³ |
| `σ` | Tensión superficial | N/m |
| `τ` | Esfuerzo cortante | Pa |
| `ω` | Velocidad angular / vorticidad | rad/s |
| `∀` o `V` | Volumen | m³ |

**Subíndices comunes:** `C` centroide · `CP` centro de presión · `abs` absoluto ·
`man` manométrico · `L` pérdida (loss) · `b` bomba · `t` turbina · `w` pared
(wall) · `∞` corriente libre · `m` modelo · `p` prototipo · `s` succión

---

[⬅ Índice](./README.md) · [Tablas de propiedades ➡](./12-tablas-de-propiedades.md)
