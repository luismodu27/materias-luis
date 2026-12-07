# Plan de estudio, errores comunes y estrategia de examen

[⬅ Índice](./README.md)

---

## Contenido

1. [Plan de 16 semanas](#1-plan-de-16-semanas)
2. [Las 25 trampas más frecuentes](#2-las-25-trampas-más-frecuentes)
3. [Estrategia para resolver cualquier problema](#3-estrategia-para-resolver-cualquier-problema)
4. [Cómo presentar el examen](#4-cómo-presentar-el-examen)
5. [Qué memorizar y qué no](#5-qué-memorizar-y-qué-no)
6. [Ideas de proyecto integrador](#6-ideas-de-proyecto-integrador)
7. [Cómo se conecta con el resto de la carrera](#7-cómo-se-conecta-con-el-resto-de-la-carrera)

---

## 1. Plan de 16 semanas

> **Compromiso realista:** 4–5 horas por semana fuera de clase. Ese es el
> presupuesto con el que está armado este plan.

| Sem | Tema | Lectura | Práctica | Meta |
|---|---|---|---|---|
| **1** | Repaso + Propiedades | [`00`](./00-prerrequisitos.md) completo + [`01`](./01-propiedades-de-los-fluidos.md) §1–5 | Autodiagnóstico de `00` | Resolver el autodiagnóstico con ≤4 fallos |
| **2** | Viscosidad y propiedades | [`01`](./01-propiedades-de-los-fluidos.md) §6–11 | Problemas 1–5 | Explicar `τ = μ du/dy` sin ver |
| **3** | Hidrostática y manometría | [`02`](./02-estatica-de-fluidos.md) §1–4 | Problemas 6–7 | Resolver un manómetro de 3 fluidos sin errores de signo |
| **4** | Fuerzas sobre superficies | [`02`](./02-estatica-de-fluidos.md) §5–6 | Problemas 8–10 | Fuerza y centro de presión en <10 min |
| **5** | Flotación + **1er parcial** | [`02`](./02-estatica-de-fluidos.md) §7–9 | Problema 11 + repasar trampas 1–8 | ⭐ **PARCIAL 1** |
| **6** | Cinemática y volumen de control | [`03`](./03-cinematica-y-ecuaciones-fundamentales.md) §1–6 | — | Explicar sistema vs VC y el RTT |
| **7** | Continuidad y Bernoulli | [`03`](./03-cinematica-y-ecuaciones-fundamentales.md) §7–10 | Problemas 12–15 | Recitar las **6 restricciones de Bernoulli** |
| **8** | Ecuación de energía | [`03`](./03-cinematica-y-ecuaciones-fundamentales.md) §11 | Problema 16 | Calcular potencia de bomba con eficiencias |
| **9** | Cantidad de movimiento | [`03`](./03-cinematica-y-ecuaciones-fundamentales.md) §12–13 | Problemas 17–18 | Resolver un codo con signos correctos |
| **10** | Análisis dimensional + **2do parcial** | [`04`](./04-analisis-dimensional-y-semejanza.md) completo | Problemas 19–20 | ⭐ **PARCIAL 2** |
| **11** | Reynolds, laminar, Moody | [`05`](./05-flujo-en-tuberias.md) §1–6 | Problema 21 | Resolver Colebrook por iteración |
| **12** | Pérdidas y tipos de problema | [`05`](./05-flujo-en-tuberias.md) §7–9 | Problema 22 | Los 3 tipos de problema |
| **13** | Sistemas de tuberías | [`05`](./05-flujo-en-tuberias.md) §10–12 | Problemas 23–24 | Serie vs paralelo sin confundirse |
| **14** | Flujo externo | [`06`](./06-flujo-externo.md) completo | Problemas 25–26 | Capa límite y arrastre |
| **15** | Turbomaquinaria | [`07`](./07-turbomaquinaria.md) completo | Problemas 27–30 | Punto de operación y NPSH |
| **16** | Integración + **3er parcial** | [`08`](./08-medicion-e-instrumentacion.md) + [`10`](./10-formulario.md) | Todas las trampas | ⭐ **PARCIAL 3** + proyecto |

### Rutina semanal sugerida

```
LUNES (1 h)      Leer la sección de la semana ANTES de la clase.
                 Marca lo que no entiendas; pregúntalo en clase.

MIÉRCOLES (1 h)  Releer con el cuaderno. Reescribe las fórmulas clave
                 A MANO (funciona: la memoria motora es real).

VIERNES (1.5 h)  Resolver los problemas de la semana TAPANDO la solución.
                 Si te atoras >15 min, abre la solución, entiéndela,
                 CIERRA y vuelve a hacerlo desde cero.

DOMINGO (0.5 h)  Repaso rápido del formulario. Solo mirar, sin escribir.
                 5 minutos por unidad ya vista → repaso espaciado.
```

---

## 2. Las 25 trampas más frecuentes

> **Léelas la noche antes de cada parcial.** Cada una vale entre 5 y 20 puntos.

### Unidades y datos

| # | ⚠️ Trampa | ✅ Corrección |
|---|---|---|
| 1 | Usar presión **manométrica** en `P = ρRT` | Gas ideal exige **presión y temperatura ABSOLUTAS** |
| 2 | Olvidar `K = °C + 273.15` | Cualquier fórmula con `T` va en **Kelvin** |
| 3 | Confundir `μ` (Pa·s) con `ν` (m²/s) | `ν = μ/ρ`. En aire, `μ` es menor que en agua pero `ν` es **15 veces mayor** |
| 4 | Usar el diámetro **nominal** de la tubería | Usa siempre el **diámetro interior** real |
| 5 | Dejar `ε` en mm y `D` en m | `ε/D` es adimensional: ambos en la misma unidad |
| 6 | Usar `P_atm = 101.3 kPa` en una ciudad alta | En CDMX son **77.5 kPa**. Afecta NPSH y densidades |
| 7 | Confundir `γ` (N/m³) con `SG` (adimensional) | Si no tiene unidades, es `SG` |

### Estática

| # | ⚠️ Trampa | ✅ Corrección |
|---|---|---|
| 8 | Signos invertidos en manometría | **Bajas → sumas; subes → restas.** Dibuja el recorrido con flecha |
| 9 | Usar `y_C` donde va `h_C` en compuertas inclinadas | `h_C` es **vertical**; `y_C` va **sobre el plano**. `h = y sen θ` |
| 10 | Usar `I_xx` no centroidal en `y_CP` | La fórmula pide `I_xx,C` (respecto al **centroide**) |
| 11 | Poner el centro de presión **arriba** del centroide | **Siempre** está por debajo |
| 12 | Usar `F = P_C A` en una superficie **curva** | No aplica: descompón en `F_H` (proyección vertical) y `F_V` (peso del volumen encima) |
| 13 | En Arquímedes, usar `ρ` del cuerpo o el volumen total | `F_B = ρ_FLUIDO · g · V_SUMERGIDO` |
| 14 | En `GM`, usar el `I` del cuerpo | `I₀` es el de la **huella en la línea de flotación** |

### Ecuaciones fundamentales

| # | ⚠️ Trampa | ✅ Corrección |
|---|---|---|
| 15 | Usar Bernoulli donde hay fricción o bombas | Usa la **ecuación general de la energía** con `h_L`, `h_b`, `h_t` |
| 16 | Poner `h_L` del lado equivocado | `h_L` va **siempre** del lado del punto 2 (salida), con signo **positivo** |
| 17 | Tratar momentum como escalar | Es **VECTORIAL**: una ecuación por eje, con signos por **dirección** |
| 18 | Usar presión **absoluta** en las fuerzas del volumen de control | **Manométrica**: la atmósfera empuja por fuera y se cancela |
| 19 | Olvidar `α = 2` en flujo laminar | Duplica la carga de velocidad. En turbulento `α ≈ 1` |
| 20 | Decir "en flujo permanente la aceleración es cero" | Solo `∂V/∂t = 0`; la aceleración **convectiva** puede ser enorme |
| 21 | Usar `A₁V₁ = A₂V₂` con gases a distinta presión | Esa forma es **solo incompresible**. Usa `ρ₁A₁V₁ = ρ₂A₂V₂` |

### Tuberías y máquinas

| # | ⚠️ Trampa | ✅ Corrección |
|---|---|---|
| 22 | Usar `f = 64/Re` en turbulento | Solo vale para `Re < 2300` |
| 23 | En **paralelo**, sumar las pérdidas | En paralelo `h_L` es **la misma**; se suman los **caudales** |
| 24 | Olvidar la pérdida de salida `K = 1.0` | Toda descarga a un depósito la tiene |
| 25 | Signo de `z_s` invertido en NPSH | **`+` si el tanque está arriba de la bomba; `−` si está abajo**. Y todo en **absolutas** |

---

## 3. Estrategia para resolver cualquier problema

```
╔══════════════════════════════════════════════════════════════════════════╗
║  PASO 1 — DIBUJA                                                          ║
║    Siempre. Aunque el problema traiga figura, redibújala TÚ.              ║
║    Marca: puntos 1 y 2, el datum (z = 0), el volumen de control,          ║
║    todas las fuerzas, todos los flujos con su dirección.                  ║
║                                                                           ║
║  PASO 2 — LISTA DATOS Y UNIDADES                                          ║
║    Convierte TODO al SI antes de calcular nada.                           ║
║    Anota lo que buscas con su símbolo.                                    ║
║                                                                           ║
║  PASO 3 — CLASIFICA EL FLUJO                                              ║
║    ¿Permanente? ¿Incompresible? ¿Laminar o turbulento? ¿Viscoso?          ║
║    ¿Interno o externo? Esto decide qué ecuación puedes usar.              ║
║                                                                           ║
║  PASO 4 — ELIGE LA ECUACIÓN                                               ║
║    ¿Velocidad o caudal en otra sección? → CONTINUIDAD                     ║
║    ¿Presión, altura, potencia?          → ENERGÍA / BERNOULLI             ║
║    ¿FUERZA sobre algo?                  → CANTIDAD DE MOVIMIENTO          ║
║    ¿Par o potencia de máquina rotatoria?→ MOMENTO DE MOMENTUM             ║
║    (Casi siempre necesitas DOS: continuidad + una de las otras)           ║
║                                                                           ║
║  PASO 5 — ESCRIBE LA ECUACIÓN COMPLETA, LUEGO TACHA                       ║
║    Escribe la forma general y tacha explícitamente los términos que       ║
║    se anulan, ANOTANDO POR QUÉ. Los maestros dan puntos por eso.          ║
║      Ej:  P₁/γ + V₁²/2g + z₁ + h_b = P₂/γ + V₂²/2g + z₂ + h_t + h_L      ║
║           P₁=0 (superficie libre)  V₁≈0 (depósito grande)                ║
║                                                                           ║
║  PASO 6 — DESPEJA SIMBÓLICAMENTE, LUEGO SUSTITUYE                         ║
║    Deja los números para el final. Menos errores y más puntos parciales.  ║
║                                                                           ║
║  PASO 7 — VERIFICA (esto es lo que separa un 8 de un 10)                  ║
║    ✓ ¿Las DIMENSIONES cuadran?                                            ║
║    ✓ ¿El ORDEN DE MAGNITUD tiene sentido? (¿velocidad de 500 m/s          ║
║      en una tubería? Está mal.)                                           ║
║    ✓ ¿El SIGNO tiene sentido físico?                                      ║
║    ✓ ¿Puedo verificarlo por otro camino? (prisma de presiones,            ║
║      balance de energía, Hagen-Poiseuille vs Darcy...)                    ║
║                                                                           ║
║  PASO 8 — INTERPRETA                                                      ║
║    Escribe una frase de qué significa el resultado. Muchos maestros        ║
║    dan puntos por esto, y a ti te enseña a detectar disparates.           ║
╚══════════════════════════════════════════════════════════════════════════╝
```

### Valores de "olfato" (sanity check)

Si tu resultado se sale de estos rangos, **revisa antes de entregar**:

| Cantidad | Rango normal |
|---|---|
| Velocidad en tubería de agua | 0.5 – 4 m/s |
| Velocidad en ducto de aire | 3 – 15 m/s |
| Presión en instalación hidráulica de edificio | 100 – 500 kPa |
| Presión en hidráulica de potencia | 100 – 350 bar |
| Factor de fricción `f` | 0.008 – 0.10 |
| Reynolds en tubería de agua | 10⁴ – 10⁶ |
| Carga de bomba centrífuga (1 etapa) | 5 – 80 m |
| Eficiencia de bomba | 0.5 – 0.9 |
| `C_D` de un cuerpo romo | 0.2 – 2.0 |
| `NPSH` disponible | 2 – 10 m |

---

## 4. Cómo presentar el examen

**Antes:**
- Lee **todo** el examen en los primeros 3 minutos. Identifica el más fácil.
- **Empieza por el que más dominas.** Ganas confianza y aseguras puntos.
- Anota en una esquina las 5 fórmulas que más miedo te den, **antes de que se te
  olviden por los nervios**.

**Durante:**
- **Reparte el tiempo por puntos:** si un problema vale 30 % y el examen dura
  90 min, dale ~27 min. Cuando se acabe, pasa al siguiente aunque no lo hayas
  terminado.
- **Nunca dejes un problema en blanco.** Escribe el diagrama, la ecuación
  aplicable y las hipótesis. Eso solo ya vale puntos parciales.
- **Escribe las hipótesis explícitamente.** "Supongo flujo permanente e
  incompresible; desprecio pérdidas menores." Es lo que un ingeniero hace.
- **Encierra tu respuesta final** con unidades. Sin unidades, la respuesta está
  incompleta.

**Después de terminar:**
- Revisa **unidades** de cada respuesta.
- Revisa **órdenes de magnitud**.
- Revisa que hayas contestado **todo lo que preguntaban** (muchos problemas
  tienen incisos a, b, c y se olvida el c).

---

## 5. Qué memorizar y qué no

### ⭐ Memoriza obligatoriamente (te lo piden sin formulario)

```
P = P₀ + ρgh                                       hidrostática
F_R = ρ g h_C A                                    fuerza sobre superficie plana
y_CP = y_C + I_xx,C/(y_C A)                        centro de presión
F_B = ρ_f g V_desplazado                           Arquímedes
Q = AV ;  ṁ = ρAV                                  continuidad
P/γ + V²/2g + z = cte                              Bernoulli
Las 6 RESTRICCIONES de Bernoulli
P₁/γ+V₁²/2g+z₁+h_b = P₂/γ+V₂²/2g+z₂+h_t+h_L       energía
ΣF = Σ(ṁV)_sale − Σ(ṁV)_entra                     momentum
Ẇ = γQh/η                                          potencia
Re = ρVD/μ = VD/ν ;  Re_crítico = 2300             régimen
h_L = f(L/D)(V²/2g)                                Darcy–Weisbach
h_L = K_L V²/2g                                    pérdidas menores
f = 64/Re (laminar)                                factor de fricción
τ = μ du/dy                                        viscosidad
F_D = C_D(½ρV²)A                                   arrastre
NPSH_a = P_atm/γ ± z_s − h_L,s − P_v/γ             cavitación
Q ∝ N, H ∝ N², Ẇ ∝ N³                             afinidad
```

### 📋 Consulta en formulario (no vale la pena memorizar)

- Ecuación de Colebrook / Haaland / Swamee–Jain (pero **sí** el procedimiento)
- Tablas de `K_L`, `ε`, `C_D`
- Correlaciones de capa límite
- Propiedades del agua y del aire (pero **sí** los valores a 20 °C)
- Momentos de inercia de figuras poco comunes

### 🧠 Entiende, no memorices

- **Por qué** el CP está debajo del centroide
- **Por qué** la presión baja donde la velocidad sube
- **Por qué** el diagrama de Moody tiene esos dos ejes y no otros
- **Por qué** los álabes van curvados hacia atrás
- **Por qué** estrangular no ahorra energía y un VFD sí
- **Por qué** los hoyuelos de la pelota de golf reducen el arrastre
- **Por qué** un fluido en reposo no soporta esfuerzo cortante

> Si entiendes el *por qué*, puedes reconstruir la fórmula. Si solo memorizas la
> fórmula, cualquier variación del problema te tumba.

---

## 6. Ideas de proyecto integrador

Ordenadas de menor a mayor dificultad. Todas combinan *Análisis de Fluidos* con
otras materias de tu semestre.

### Nivel 1 — Accesible con material de ferretería

| Proyecto | Descripción | Materias que integra |
|---|---|---|
| **Viscosímetro de caída de bola** | Tubo con glicerina, esferas de distinto tamaño, cronómetro. Determina `μ` con la ley de Stokes y compara con tablas. Análisis de incertidumbre. | Fluidos + Metrología + Estadística |
| **Verificación de Torricelli** | Botella con orificios a distintas alturas; mide el alcance del chorro y compara con `V = √(2gh)`. Determina `C_d` experimental. | Fluidos + Estadística |
| **Manómetro diferencial casero** | Manguera transparente en U + regla; mide la caída de presión de un tramo de manguera de jardín a distintos caudales. Grafica `h_L` vs `Q²`. | Fluidos + Metrología |

### Nivel 2 — Con electrónica

| Proyecto | Descripción | Materias que integra |
|---|---|---|
| **Medidor de flujo calibrado** ⭐ | Sensor de turbina YF-S201 + ESP32/Arduino. Calibración gravimétrica (recolectar y pesar), ajuste por mínimos cuadrados, reporte de incertidumbre, display LCD. | Fluidos + Electrónica digital + Metrología + Estadística + Programación |
| **Control PID de nivel** ⭐ | Tanque con sensor de presión hidrostática (MPX5010) y bomba controlada por PWM. Sintonizar PID y graficar la respuesta. | Fluidos + Electrónica analógica + digital + Control |
| **Sistema de riego automatizado** | Diseño hidráulico completo de la red (Darcy–Weisbach, selección de bomba) + electroválvulas + sensor de humedad + programación por horarios. | Fluidos + Electrónica digital + Programación |
| **Anemómetro y curva de ventilador** | Tubo de Pitot + transductor diferencial; medir la curva `P` vs `Q` de un ventilador de computadora y su punto de operación en un gabinete real. | Fluidos + Electrónica + Máquinas eléctricas |

### Nivel 3 — Proyecto grande

| Proyecto | Descripción | Materias que integra |
|---|---|---|
| **Banco de pruebas de bomba** ⭐⭐ | Bomba + variador de frecuencia + medidor de flujo + 2 transductores de presión + medición de corriente. Trazar automáticamente las curvas `H-Q`, `η-Q`, `P-Q` a distintas velocidades y **verificar experimentalmente las leyes de afinidad**. | Fluidos + Electrónica analógica + digital + Máquinas eléctricas + Programación |
| **Túnel de viento didáctico** ⭐⭐ | Sección de pruebas + ventilador + balanza de arrastre con celda de carga + Pitot. Medir `C_D` de distintos cuerpos y comparar con tablas. | Fluidos + Mecánica de materiales + Electrónica + Procesos de fabricación |
| **Simulador de redes de tuberías** | Implementar Hardy Cross en Python con interfaz gráfica; validar contra EPANET (gratuito). | Fluidos + Métodos numéricos + Álgebra lineal + Programación |
| **Banco neumático con secuencia** | 3 cilindros neumáticos, válvulas 5/2 con solenoide, sensores de fin de carrera, secuencia programada en Arduino o PLC. Cálculo de consumo de aire. | Fluidos + Electrónica digital + Mecanismos + Programación |

> 💡 **Consejo de proyecto:** el proyecto que más impresiona no es el más
> complejo, sino el que **mide algo, lo compara con la teoría y explica la
> diferencia**. Un viscosímetro de bola bien hecho, con análisis de
> incertidumbre y discusión de por qué difiere 8 % del valor de tabla, vale más
> que un banco carísimo sin análisis.

---

## 7. Cómo se conecta con el resto de la carrera

### Lo que ya traes (y aquí se usa)

| Materia previa | Qué se usa aquí |
|---|---|
| **Cálculo diferencial e integral** | Derivadas, integrales de área y volumen |
| **Cálculo vectorial** | `∇`, divergencia, rotacional, integrales de superficie, teorema de Gauss |
| **Álgebra lineal** | Sistemas de ecuaciones en redes de tuberías |
| **Ecuaciones diferenciales** | Separación de variables (hidrostática, vaciado de tanques) |
| **Métodos numéricos** | Newton–Raphson y punto fijo (Colebrook), interpolación (tablas) |
| **Estática** | Equilibrio, centroides, momentos de inercia de área |
| **Dinámica** | 2ª ley, momentum, energía, movimiento relativo, sistema vs VC |
| **Mecánica de materiales** | Esfuerzo cortante, `τ = Gγ` vs `τ = μdγ/dt`, recipientes a presión, pandeo de vástagos |
| **Termodinámica** | Gas ideal, 1ª ley, entalpía, presión de vapor, procesos |
| **Electromagnetismo** | Teorema de la divergencia, ley de Faraday (medidor magnético) |
| **Análisis de circuitos** | Analogía redes hidráulicas ↔ circuitos (Kirchhoff) |
| **Metrología** | Calibración, incertidumbre, exactitud vs precisión |
| **Estadística** | Mínimos cuadrados, propagación de errores |
| **Química** | Densidad, moles, tensión superficial, cohesión/adhesión |
| **Programación básica** | Implementar Colebrook, Hardy Cross, adquisición de datos |

### Lo que se va a usar de esta materia (adelante)

| Materia futura | Qué de aquí se usa |
|---|---|
| **Sistemas hidráulicos y neumáticos** (6°) | Todo: `F = PA`, `v = Q/A`, pérdidas, cavitación, bombas de desplazamiento positivo, gas ideal |
| **Transferencia de calor** | Convección: `Re`, `Nu = f(Re,Pr)`, capa límite térmica, flujo interno y externo |
| **Instrumentación y control** | Sensores de presión, nivel y caudal; señales 4–20 mA; función de transferencia de sistemas hidráulicos |
| **Diseño de elementos mecánicos** | Lubricación de cojinetes (hidrodinámica), sellos |
| **Máquinas eléctricas** (5°) | Motores de bomba, variadores de frecuencia, curvas par-velocidad |
| **Control** | Rigidez hidráulica `k = E_v A²/V`, frecuencia natural, respuesta de servoválvulas |
| **Robótica** | Actuadores hidráulicos y neumáticos, aerodinámica de drones |
| **Manufactura / procesos** | Moldeo por inyección (flujo no newtoniano), corte por chorro de agua, fundición |
| **Energías renovables** | Turbinas hidráulicas y eólicas, `C_p` de Betz |
| **HVAC / refrigeración** | Ductos, ventiladores, pérdidas, selección de equipos |

### Dónde lo vas a usar como ingeniero mecatrónico

```
🏭 AUTOMATIZACIÓN INDUSTRIAL
   Diseño de circuitos hidráulicos y neumáticos, selección de cilindros,
   dimensionamiento de compresores y unidades de mantenimiento.

🤖 ROBÓTICA
   Actuadores de fuerza (hidráulicos), pinzas neumáticas, refrigeración
   de servomotores, aerodinámica de drones y AUV.

⚡ ENERGÍA
   Selección de bombas y ventiladores, eficiencia energética con VFD,
   turbinas micro-hidráulicas, aerogeneradores.

🌡️ TÉRMICA
   Sistemas de enfriamiento de gabinetes y electrónica de potencia,
   intercambiadores de calor, HVAC.

📡 INSTRUMENTACIÓN
   Selección, instalación y calibración de sensores de presión, nivel y
   caudal; integración con PLC y SCADA.

🖨️ MANUFACTURA AVANZADA
   Impresión 3D (flujo de polímero fundido), corte por chorro de agua,
   moldeo por inyección, microfluídica.
```

---

## 8. Recursos adicionales

| Recurso | Para qué |
|---|---|
| **EPANET** (EPA, gratuito) | Simular redes de tuberías. Ideal para proyectos |
| **FluidSIM** / **Automation Studio** | Simular circuitos hidráulicos y neumáticos |
| **Python + `fluids` (librería)** | Colebrook, `K_L`, propiedades, todo automatizado |
| **Engineering ToolBox** (web) | Tablas y calculadoras rápidas |
| **NPTEL — Fluid Mechanics** (YouTube, IIT) | Curso completo en inglés con subtítulos |
| **Fluid Mechanics 101** (YouTube) | Explicaciones visuales excelentes, especialmente CFD |
| **Catálogos de fabricantes** (Grundfos, Xylem, Franklin) | Curvas de bombas reales. Grundfos tiene un selector en línea gratuito |
| **Simulador de esta guía** | [`herramientas/simulador-fluidos.html`](./herramientas/simulador-fluidos.html) |

---

[⬅ Índice](./README.md) · [Glosario ➡](./14-glosario.md)
