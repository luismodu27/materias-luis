# Unidad 8 · Medición de flujo e instrumentación

[⬅ Índice](./README.md) · [⬅ U7 Turbomaquinaria](./07-turbomaquinaria.md) · [Siguiente: U9 Puente a potencia fluida ➡](./09-puente-potencia-fluida.md)

> **Esta es TU unidad como mecatrónico.** Aquí la mecánica de fluidos se conecta
> con la electrónica: cómo convertir presión, nivel, velocidad y caudal en una
> señal eléctrica que un microcontrolador o un PLC pueda leer y controlar.
>
> 🔗 Conecta con **Metrología** (1°), **Estadística** (2°), **Análisis de
> circuitos** (4°), y con **Electrónica analógica y digital** (este mismo semestre).

---

## Contenido

1. [Medición de presión](#1-medición-de-presión)
2. [Medición de nivel](#2-medición-de-nivel)
3. [Medición de velocidad](#3-medición-de-velocidad-puntual)
4. [Medición de caudal](#4-medición-de-caudal)
5. [Comparación y selección de medidores](#5-comparación-y-selección-de-medidores-de-caudal)
6. [Señales, acondicionamiento y adquisición](#6-señales-acondicionamiento-y-adquisición)
7. [Calibración e incertidumbre](#7-calibración-e-incertidumbre)
8. [Instalación: los errores que arruinan la medición](#8-instalación-los-errores-que-arruinan-la-medición)
9. [Resumen y checklist](#9-resumen-de-la-unidad)

---

## 1. Medición de presión

### 1.1 Tecnologías

| Tecnología | Principio | Rango típico | Precisión |
|---|---|---|---|
| **Columna de líquido** (manómetro en U) | Hidrostática `P = ρgh` | 0 – 200 kPa | 0.1 – 1 % |
| **Tubo de Bourdon** | Un tubo curvo aplanado se endereza con la presión | 0 – 700 bar | 0.5 – 2 % |
| **Diafragma / fuelle** | Deformación elástica de una membrana | 0 – 50 bar | 0.5 % |
| **Piezorresistivo** (galgas en silicio) | La resistencia cambia con la deformación | 0 – 1000 bar | 0.1 – 0.5 % |
| **Capacitivo** | Cambia la distancia entre placas → cambia `C` | Vacío – 100 bar | **0.05 %** |
| **Piezoeléctrico** | Genera carga al deformarse | Dinámica (no estática) | 1 % |
| **Óptico / fibra** | Interferometría | Especiales | 0.1 % |

### 1.2 El transductor piezorresistivo — el más usado en mecatrónica

```
          Presión
             ↓↓↓
        ┌────────────┐
        │  DIAFRAGMA │  ← se flexiona
        │   ┌─┐  ┌─┐ │
        │   │R│  │R│ │  ← 4 galgas extensométricas en PUENTE DE WHEATSTONE
        └───┴─┴──┴─┴─┘
              │
        V_salida (mV) → amplificador → 4-20 mA o 0-5 V
```

**Puente de Wheatstone completo:**
```
V_salida = V_exc × (ΔR/R)          típico: 2 mV/V a fondo de escala
```
Con excitación de 10 V → **20 mV** a plena escala. Necesita un amplificador de
instrumentación (INA125, AD620, HX711).

> 🔗 **Análisis de circuitos (4° sem):** el puente de Wheatstone es exactamente el
> mismo que usaste ahí. Aquí le pones un diafragma encima.
>
> 🔗 **Electrónica analógica (este semestre):** el acondicionamiento (amplificador
> de instrumentación, filtro paso-bajas, compensación de offset y de temperatura)
> es material de tu otra materia. **Puedes hacer un proyecto que use las dos.**

### 1.3 Tipos de referencia

| Tipo | Referencia | Uso |
|---|---|---|
| **Absoluta** | Vacío sellado | Barómetros, altímetros, procesos de vacío |
| **Manométrica** (*gauge*) | Atmósfera (por un venteo) | La mayoría de las aplicaciones |
| **Diferencial** | Otra presión del proceso | Caudal por `ΔP`, nivel, filtros |
| **Sellada** | Atmósfera de referencia sellada a 1 atm | Ambientes húmedos o sucios |

> ⚠️ Un sensor **manométrico** tiene un pequeño **venteo** a la atmósfera. Si lo
> tapas (o se moja), las lecturas se corren con el clima. Es una falla de campo
> muy común.

---

## 2. Medición de nivel

| Método | Principio | Ventaja / desventaja |
|---|---|---|
| **Hidrostático** | `h = P/(ρg)` con un sensor en el fondo | Simple y barato / **depende de `ρ`** (cambia con temperatura y composición) |
| **Burbujeo** (*bubbler*) | Se inyecta aire por un tubo; la presión necesaria = `ρgh` | El sensor no toca el líquido / necesita aire comprimido |
| **Ultrasónico** | Tiempo de vuelo del eco | Sin contacto / le afectan espuma, vapor, temperatura |
| **Radar (TDR o sin contacto)** | Ondas electromagnéticas | Muy preciso, no le afecta el vapor / caro |
| **Capacitivo** | El líquido cambia la constante dieléctrica | Sin partes móviles / depende del fluido |
| **Flotador** | Boya + potenciómetro o reed switch | Barato / partes móviles, se atora |
| **Celda de carga** | Se pesa el tanque completo | Muy exacto, independiente de `ρ` / caro, estructura |

**Nivel en tanque presurizado (medición diferencial):**
```
h = (P_fondo − P_superior)/(ρ g)
```
Se usa un transmisor de `ΔP` con dos tomas. Es el estándar en la industria.

---

## 3. Medición de velocidad puntual

| Instrumento | Principio | Notas |
|---|---|---|
| **Tubo de Pitot-estático** | `V = √(2(P₀−P)/ρ)` | Robusto, barato, estándar. Mide en un punto. |
| **Anemómetro de copas / veleta** | Rotación proporcional a `V` | Meteorología |
| **Anemómetro de hilo caliente** (*hot-wire*) | Un hilo se enfría con el flujo; se mide la potencia para mantenerlo caliente | **Altísima respuesta en frecuencia** (kHz) → mide turbulencia. Frágil. |
| **LDA / LDV** (Doppler láser) | Efecto Doppler de partículas trazadoras | No invasivo, muy preciso. Caro. |
| **PIV** (velocimetría por imágenes) | Dos fotos consecutivas de partículas + correlación | **Da el campo completo 2D/3D**. Muy caro. |

### El tubo de Pitot en la práctica

```
V = √( 2 (P₀ − P_estática) / ρ )
```

Para aire, con un manómetro de agua que marca `h` mm:
```
ΔP = ρ_agua g h        →       V = √(2 ρ_agua g h/ρ_aire)
```

**Ejemplo:** `h = 20 mm H₂O`, aire a 20 °C:
```
ΔP = 998 × 9.81 × 0.020 = 195.8 Pa
V = √(2 × 195.8/1.204) = √325.3 = 18.0 m/s
```

> ⚠️ El Pitot mide velocidad **puntual**. Para obtener el caudal hay que hacer un
> **barrido de la sección** (método de los centroides de área iguales, o
> log-Tchebycheff) e integrar. Es un procedimiento normalizado en ductos de HVAC.

---

## 4. Medición de caudal

### 4.1 Medidores de presión diferencial (los más comunes)

Todos se basan en **Bernoulli + continuidad**: si estrechas el paso, la velocidad
sube y la presión baja; midiendo `ΔP` obtienes `Q`.

```
     ┌───────────────────────────────────────────────────┐
     │   Q = C_d · A₂ · √( 2 ΔP / (ρ(1 − β⁴)) )          │
     │                                                    │
     │   β = d/D  (relación de diámetros)                 │
     └───────────────────────────────────────────────────┘
```

A veces se agrupa `C = C_d/√(1−β⁴)` (coeficiente de descarga del medidor).

| Medidor | `C_d` | Pérdida permanente | Costo | Notas |
|---|---|---|---|---|
| **Venturi** | 0.95 – 0.99 | **10 – 20 %** de `ΔP` | Alto | El mejor: poca pérdida, resistente a suciedad |
| **Tobera de flujo** | 0.95 – 0.99 | 30 – 40 % | Medio | Compacto, para vapor y alta temperatura |
| **Placa de orificio** | **0.60 – 0.62** | **60 – 80 %** | **Bajo** | El más usado por barato; se erosiona el borde |
| **Tubo de Dall** | 0.95 | 5 – 10 % | Alto | Mínima pérdida |

```
   VENTURI                     TOBERA                  PLACA DE ORIFICIO
   ──────╲      ╱──────       ──────╲                  ──────┤ ├──────
          ╲____╱                     ╲___                    │ │
   ──────╱      ╲──────       ──────╱    ╲──          ──────┤ ├──────
   convergente + divergente   convergente             solo un agujero
   PÉRDIDA MÍNIMA             PÉRDIDA MEDIA           PÉRDIDA ALTA, BARATO
```

**Relación `β` recomendada:** 0.2 – 0.75. Fuera de ese rango la incertidumbre
crece mucho. Óptimo típico: `β ≈ 0.5 – 0.6`.

> ⚠️ **`ΔP ∝ Q²`** → el rango útil (*rangeability*) es pobre: típicamente 3:1 o
> 4:1. A caudal bajo, `ΔP` es tan pequeño que se pierde en el ruido. Este es el
> gran defecto de los medidores de `ΔP`.

### 4.2 Rotámetro (área variable)

```
        ▲ Q
       ╱ ╲
      │ ● │  ← flotador; sube hasta que el peso, el empuje
      │   │     y el arrastre se equilibran
      │   │
      ╱   ╲   ← tubo cónico transparente
     ▲ Q
```

`ΔP` es **constante**; lo que varía es el área de paso. La posición del flotador
es proporcional al caudal.

**Ventajas:** barato, lectura directa sin energía, rango 10:1.
**Desventajas:** debe montarse **vertical**, la escala depende del fluido y de la
densidad, precisión modesta (±2 %).

### 4.3 Medidores volumétricos / de desplazamiento positivo

Cuentan volúmenes discretos: engranes ovalados, disco nutante, pistón oscilante.

- **Muy exactos** (±0.1 %) — se usan para facturación (gasolina, gas doméstico).
- Buenos para **líquidos viscosos** (a diferencia de casi todos los demás).
- Tienen partes móviles → desgaste, no toleran sólidos.

### 4.4 Medidor de turbina

Un rotor gira a velocidad proporcional al caudal; un sensor de reluctancia o
Hall cuenta los pulsos.

```
f [Hz] = K · Q          K = "factor K" en pulsos/litro
```

> 🔗 **¡Este es el medidor más "mecatrónico" de todos!** Su salida ya es un tren
> de pulsos digital: se conecta directo a un pin de interrupción de un Arduino o
> a un contador rápido de PLC. Los sensores de flujo de agua tipo YF-S201 que
> cuestan $60 MXN son medidores de turbina.
>
> **Código típico:**
> ```
> Q [L/min] = pulsos_por_segundo / factor_K
> ```
> El factor K se obtiene **calibrando** (llena un recipiente de volumen conocido y
> cuenta pulsos).

- Precisión ±0.5 %, rango 10:1
- ⚠️ Necesita líquido limpio y baja viscosidad; los cojinetes se desgastan

### 4.5 Medidor electromagnético (magnético)

Basado en la **ley de Faraday**: un conductor (el líquido) que se mueve a través
de un campo magnético genera una fem.

```
     E = B · D · V           →      Q = V·A
```

```
        ┌── bobina (campo B) ──┐
   ════════════════════════════════►  flujo
        │ ●electrodo    electrodo● │
        └──────────────────────────┘
              E = B D V  (mV)
```

**Ventajas:**
- **Cero obstrucción, cero pérdida de presión** ✅
- Precisión ±0.2 – 0.5 %
- Rango 20:1 o más
- No le afecta la viscosidad, densidad, temperatura ni el perfil (casi)
- Maneja lodos, pulpas, líquidos sucios

**Limitación crítica:** **el fluido debe ser conductor** (`> 5 µS/cm`). Funciona
con agua, ácidos, lodos… **NO funciona con aceite, hidrocarburos, agua
desmineralizada ni gases.**

### 4.6 Medidor ultrasónico

**(a) Tiempo de tránsito (*transit time*)** — para líquidos limpios:

```
   Emisor A ↘         ↗ Receptor B
              ╲     ╱
   ════════════╲══╱════════════►  flujo
                ╳
   El pulso A→B (a favor) viaja MÁS RÁPIDO que B→A (en contra)

     V = (L/(2 cos θ)) · (1/t_AB − 1/t_BA)
```

**(b) Doppler** — para líquidos con partículas o burbujas:
```
Δf = 2 f₀ V cos θ/c
```

> ⭐ **Ventaja enorme:** se puede montar en versión **clamp-on** (abrazado por
> fuera del tubo, sin cortar la tubería). Ideal para diagnóstico y para tuberías
> existentes.

### 4.7 Medidor de vórtice

Un obstáculo (*bluff body*) genera una calle de vórtices de von Kármán; un
sensor piezoeléctrico detecta su frecuencia.

```
     St = f D/V = constante ≈ 0.21      →      V = f D/St      →      Q ∝ f
```

> 🔗 **Aquí se usa el número de Strouhal de la Unidad 6.** Salida en frecuencia
> (digital), sin partes móviles, sirve para líquidos, gases y vapor. Precisión
> ±1 %. **Limitación:** necesita `Re > 20 000` (no funciona a caudal bajo).

### 4.8 Medidor de Coriolis — el rey

El fluido pasa por un tubo en U que vibra. La fuerza de Coriolis lo **retuerce**
proporcionalmente al **flujo másico**.

```
     ṁ ∝ ángulo de torsión
```

**Ventajas:**
- Mide **flujo MÁSICO directamente** (no volumétrico) — no necesita corrección por
  densidad ni temperatura
- **También mide la densidad** del fluido (por la frecuencia de resonancia)
- Precisión **±0.1 %** — la mejor disponible
- Sirve para cualquier fluido: líquidos, gases, lodos, viscosos

**Desventajas:** caro (miles de dólares), caída de presión notable, sensible a
vibraciones externas.

### 4.9 Medidor térmico (másico, para gases)

Mide cuánta potencia hace falta para mantener un elemento caliente frente al
flujo. Da **flujo másico** directamente. Es el sensor de los **MFC** (mass flow
controllers) de laboratorio y de la admisión de aire de un motor (el sensor MAF).

### 4.10 Canales abiertos

| Método | Ecuación |
|---|---|
| **Vertedor rectangular** | `Q = (2/3) C_d b √(2g) H^(3/2)` |
| **Vertedor triangular (V-notch 90°)** | `Q = (8/15) C_d √(2g) tan(θ/2) H^(5/2)` |
| **Canaleta Parshall** | `Q = K H^n` (tablas del fabricante) |

El vertedor triangular es más preciso a caudales bajos (por el exponente 5/2).

---

## 5. Comparación y selección de medidores de caudal

| Medidor | Precisión | Rango | Pérdida `ΔP` | Costo | Fluidos |
|---|---|---|---|---|---|
| Placa de orificio | ±2 % | 4:1 | Alta | $ | Líq., gas, vapor limpios |
| Venturi | ±1 % | 4:1 | Baja | $$$ | Líq., gas, algo sucios |
| Rotámetro | ±2 % | 10:1 | Media | $ | Líq., gas limpios |
| Turbina | ±0.5 % | 10:1 | Media | $$ | Líq. limpios, baja `μ` |
| Desplaz. positivo | ±0.1 % | 10:1 | Alta | $$ | Líq. viscosos |
| **Electromagnético** | ±0.3 % | 20:1 | **Cero** | $$$ | **Solo conductores** |
| Ultrasónico | ±1 % | 20:1 | **Cero** | $$$ | Líq. (limpio o sucio según tipo) |
| Vórtice | ±1 % | 15:1 | Media | $$ | Líq., gas, vapor. `Re>20k` |
| **Coriolis** | **±0.1 %** | 50:1 | Media | **$$$$** | **Todos** |
| Térmico másico | ±1 % | 50:1 | Baja | $$$ | **Gases** |

### Árbol de decisión

```
¿Qué fluido?
│
├─ GAS ─────► ¿Necesitas flujo másico?
│              ├─ Sí ─► Térmico másico o Coriolis
│              └─ No ─► Vórtice, placa de orificio, turbina
│
├─ LÍQUIDO CONDUCTOR (agua, ácidos, lodos)
│              └─► ⭐ ELECTROMAGNÉTICO (primera opción casi siempre)
│
├─ LÍQUIDO NO CONDUCTOR (aceite, gasolina, solventes)
│              ├─ Viscoso ──► Desplazamiento positivo o Coriolis
│              └─ Limpio ───► Turbina, ultrasónico, Coriolis
│
├─ VAPOR ───► Vórtice o placa de orificio
│
└─ NO PUEDO CORTAR LA TUBERÍA ──► Ultrasónico CLAMP-ON
```

---

## 6. Señales, acondicionamiento y adquisición

### 6.1 Estándares industriales de señal

| Señal | Ventajas | Desventajas |
|---|---|---|
| **4 – 20 mA** ⭐ | **Inmune al ruido** y a la caída de tensión en el cable; el "0" vivo (4 mA) **detecta cable roto**; alcanza cientos de metros | Necesita lazo de corriente |
| 0 – 10 V | Simple, se conecta directo a un ADC | Sensible al ruido y a la longitud del cable |
| 0 – 5 V | Compatible con microcontroladores | Muy sensible al ruido |
| Pulsos / frecuencia | Digital, sin errores de conversión | Necesita contador |
| HART | Digital sobre el 4–20 mA | Requiere equipo compatible |
| Modbus RTU / RS-485 | Digital, multipunto, barato | Más lento |
| IO-Link, Profibus, EtherNet/IP | Digital, rápido, diagnóstico | Caro |

> ⭐ **Por qué 4–20 mA es el estándar industrial:** en un lazo de corriente, la
> **misma corriente circula por todo el lazo** sin importar la resistencia del
> cable. Un cable de 300 m no altera la lectura. Y si el cable se corta, la
> corriente baja a 0 mA (no a 4), lo cual el sistema detecta como **falla**, no
> como "cero". Con 0–10 V no puedes distinguir "cero real" de "cable roto".

### 6.2 Conversión de la señal

**Lectura de 4–20 mA con un microcontrolador:**

```
1. Pon una resistencia de precisión de 250 Ω en el lazo
   → 4 mA × 250 Ω = 1.0 V ;  20 mA × 250 Ω = 5.0 V     (rango 1–5 V)

2. Lee con el ADC:
   V = ADC × V_ref/2^n              (n = bits del ADC)
   I = V/250

3. Escala a la variable física:
   X = X_min + (I − 4)·(X_max − X_min)/16
```

**Ejemplo:** un transmisor de 0–10 bar entrega 13.2 mA.
```
P = 0 + (13.2 − 4)(10 − 0)/16 = 9.2 × 0.625 = 5.75 bar
```

### 6.3 Resolución del ADC

```
Resolución = Rango/2^n

8 bits:  0–10 bar / 256 = 0.039 bar/cuenta
10 bits: 0–10 bar / 1024 = 0.0098 bar/cuenta      (Arduino UNO)
12 bits: 0–10 bar / 4096 = 0.0024 bar/cuenta      (ESP32, STM32)
16 bits: 0–10 bar / 65536 = 0.00015 bar/cuenta    (ADS1115 externo)
```

> ⚠️ Más bits **no** significa más exactitud si el sensor tiene ±1 % de error.
> Un ADC de 16 bits leyendo un sensor de ±1 % te da 16 bits de ruido, no de
> información. **La resolución debe ser ~1/4 de la incertidumbre del sensor.**

### 6.4 Filtrado

Las señales de presión y caudal son **ruidosas** (turbulencia, vibración de la
bomba, pulsaciones):

```
Filtro paso-bajas RC:      f_c = 1/(2πRC)
Media móvil digital:       y[n] = (1/N) Σ x[n−i]
Filtro exponencial (IIR):  y[n] = α x[n] + (1−α) y[n−1]        α ∈ (0,1)
```

> 🔗 **Electrónica analógica + digital (este semestre):** el filtro RC lo diseñas
> en analógica; el de media móvil lo programas en digital. **Un buen proyecto
> integrador:** medir caudal con un sensor de turbina, filtrar, mostrar en LCD y
> controlar una válvula con PID.

---

## 7. Calibración e incertidumbre

> 🔗 **Metrología y normalización (1er sem) + Estadística (2° sem):** esta sección
> es la aplicación directa de esas dos materias.

### 7.1 Conceptos

| Término | Definición |
|---|---|
| **Exactitud** (*accuracy*) | Qué tan cerca está la lectura del valor **verdadero** |
| **Precisión** (*repetibilidad*) | Qué tan agrupadas están las lecturas repetidas |
| **Resolución** | El cambio más pequeño detectable |
| **Linealidad** | Máxima desviación respecto a la recta ideal |
| **Histéresis** | Diferencia al subir vs al bajar |
| **Deriva** (*drift*) | Cambio de la lectura con el tiempo o la temperatura |
| **Span** | `X_max − X_min` |
| **Zero / Offset** | Lectura con entrada nula |

```
    EXACTO y PRECISO      PRECISO, no EXACTO    EXACTO, no PRECISO
         ╭───╮                 ╭───╮                 ╭───╮
         │ ⊕ │                 │   │⊕⊕              │⊕  │ ⊕
         │   │                 │   │⊕⊕              │  ⊕│⊕
         ╰───╯                 ╰───╯                 ╰───╯
       (⊕ = lecturas, centro = valor verdadero)
```

### 7.2 Calibración de un medidor de caudal — procedimiento

```
1. MÉTODO GRAVIMÉTRICO (el patrón primario):
   - Deja pasar el flujo durante un tiempo t medido con cronómetro
   - Pesa el líquido recolectado: m
   - Q_real = m/(ρ t)

2. Compara con la lectura del instrumento: Q_medido

3. Repite para 5-10 caudales distintos, 3 veces cada uno (subiendo y bajando
   para detectar histéresis)

4. Ajusta por MÍNIMOS CUADRADOS:  Q_real = a·Q_medido + b
   → a = ganancia,  b = offset

5. Calcula:
   - Error máximo = max|Q_real − Q_medido|
   - Error como % del span
   - Coeficiente de determinación R²
```

### 7.3 Propagación de incertidumbre

Si `y = f(x₁, x₂, ...)`, la incertidumbre combinada es:

```
u_y = √[ (∂f/∂x₁ · u₁)² + (∂f/∂x₂ · u₂)² + ... ]
```

**Caso muy útil — cuando `y` es un producto de potencias** `y = k x₁^a x₂^b`:

```
     (u_y/y)² = (a·u₁/x₁)² + (b·u₂/x₂)²
```
Es decir: **las incertidumbres RELATIVAS se suman en cuadratura, ponderadas por
los exponentes**.

**Ejemplo — Venturi:** `Q = C A √(2ΔP/ρ)`, o sea `Q ∝ ΔP^(1/2)`.
```
Si u_ΔP/ΔP = 2 % y u_C/C = 1 %:
u_Q/Q = √( (1 × 1%)² + (0.5 × 2%)² ) = √(1 + 1) = 1.41 %
```

> ⭐ Nota que el exponente `1/2` **reduce a la mitad** el efecto del error en
> `ΔP`. Ese es un argumento a favor de los medidores de `ΔP`... pero también
> significa que a caudal bajo (`ΔP` chiquito) el error relativo se dispara.

---

## 8. Instalación: los errores que arruinan la medición

```
❌ ERROR                                    ✅ CORRECCIÓN
────────────────────────────────────────────────────────────────────────
Medidor justo después de un codo           10–20 D rectos aguas arriba,
                                            5 D aguas abajo (ISO 5167)

Tomas de presión en la parte inferior       Líquidos: tomas laterales o
del tubo (se llenan de sedimento)           inferiores; gases: superiores

Aire atrapado en la línea de impulso        Purgar; instalar venteos en
                                            los puntos altos

Medidor no lleno de líquido                 Instalar en un punto bajo o
(magnético, ultrasónico)                    en tramo vertical ASCENDENTE

Rotámetro instalado horizontal              Debe ser VERTICAL, flujo hacia
                                            arriba

Vibración de la bomba en el sensor          Manguera flexible o soporte
                                            antivibratorio

Sensor de presión sin sifón en vapor        Sifón (cola de cochino) para
                                            proteger del calor

Cable de señal junto al cable de potencia   Separar ≥30 cm; usar cable
del motor → ruido de 60 Hz                  BLINDADO con tierra en un extremo

Rango del sensor mal elegido                Que el punto normal de operación
(mide 2 bar con sensor de 0–100)            quede entre 30 % y 70 % del span
```

> ⭐ **La regla de los 30–70 %:** un sensor típico tiene error de `±X %` del
> **span**, no de la lectura. Si mides 2 bar con un sensor de 0–100 bar y ±0.5 %
> de span, el error absoluto es ±0.5 bar = **±25 % de tu lectura**. Elige el
> rango correcto.

---

## 9. Resumen de la unidad

### Fórmulas maestras

```
PRESIÓN DIFERENCIAL (venturi, tobera, orificio)
  Q = C_d A₂ √( 2ΔP/(ρ(1 − β⁴)) )          β = d/D
  C_d: venturi 0.98, tobera 0.96, orificio 0.61

PITOT
  V = √(2(P₀ − P)/ρ)

TURBINA
  Q = f/K                                   K = factor K [pulsos/L]

ELECTROMAGNÉTICO
  E = B D V                                 (Faraday)

VÓRTICE
  V = f D/St          St ≈ 0.21

CORIOLIS
  ṁ ∝ torsión                               (mide masa directamente)

VERTEDOR RECTANGULAR
  Q = (2/3) C_d b √(2g) H^(3/2)

VERTEDOR TRIANGULAR (θ)
  Q = (8/15) C_d √(2g) tan(θ/2) H^(5/2)

SEÑAL 4-20 mA
  X = X_min + (I − 4)(X_max − X_min)/16

INCERTIDUMBRE (y = k x₁^a x₂^b)
  (u_y/y)² = (a u₁/x₁)² + (b u₂/x₂)²
```

### Checklist de dominio ✅

- [ ] Explicar cómo funciona un transductor piezorresistivo y su puente de
      Wheatstone
- [ ] Distinguir presión absoluta, manométrica, diferencial y sellada
- [ ] Calcular el caudal con un venturi o placa de orificio
- [ ] Explicar por qué el venturi pierde menos presión que la placa de orificio
- [ ] Calcular velocidad con un tubo de Pitot
- [ ] Explicar el principio de los medidores magnético, ultrasónico, de vórtice y
      de Coriolis
- [ ] Saber cuál medidor elegir para un fluido dado
- [ ] Explicar por qué el estándar industrial es 4–20 mA y no 0–10 V
- [ ] Convertir una señal de 4–20 mA a la variable física
- [ ] Calcular la resolución de un ADC y decidir cuántos bits hacen falta
- [ ] Ejecutar una calibración gravimétrica y ajustar por mínimos cuadrados
- [ ] Propagar incertidumbres en una fórmula de producto de potencias
- [ ] Listar 5 errores de instalación y su corrección

---

### 💡 Ideas de proyecto (combinando con tus otras materias)

| Proyecto | Materias que integra |
|---|---|
| **Banco de pruebas de bomba instrumentado** — mide `Q`, `P_succión`, `P_descarga`, RPM y corriente; traza la curva `H-Q` y `η-Q` automáticamente | Fluidos + Electrónica analógica + digital + Máquinas eléctricas |
| **Medidor de flujo casero calibrado** — sensor de turbina YF-S201 + ESP32, calibrado gravimétricamente, con reporte de incertidumbre | Fluidos + Metrología + Estadística + Programación |
| **Túnel de viento didáctico** — sección de pruebas con balanza de arrastre y Pitot | Fluidos + Mecánica de materiales + Electrónica |
| **Control PID de nivel** — tanque con sensor de presión hidrostática y bomba con PWM | Fluidos + Electrónica + Control |
| **Sistema de riego automatizado** — cálculo hidráulico de la red + electroválvulas + programación | Fluidos + Electrónica digital + Programación |
| **Simulador de red de tuberías** (Hardy Cross en Python) validado contra EPANET | Fluidos + Métodos numéricos + Programación |

---

[⬅ Índice](./README.md) · [Siguiente: U9 Puente a potencia fluida ➡](./09-puente-potencia-fluida.md)
