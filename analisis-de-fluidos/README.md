# Análisis de Fluidos — Guía completa

> Ingeniería Mecatrónica · 5° semestre · TecNM
> Guía **autocontenida**: nada se da por hecho. Cada herramienta matemática o
> concepto físico que viene de una materia anterior se vuelve a explicar desde cero.

---

## 0. Qué es esta materia, en una frase

**Análisis de Fluidos** es *Estática + Dinámica*, pero aplicadas a un material
que **no tiene forma propia y se deforma para siempre** cuando lo empujas de
lado. Todo lo demás sale de ahí.

En **Estática** analizabas un cuerpo rígido: `ΣF = 0`, `ΣM = 0`.
En **Dinámica** ese cuerpo se movía: `ΣF = ma`.
Aquí el "cuerpo" es agua, aceite o aire, y tiene tres complicaciones nuevas:

1. **No puedes seguir una partícula concreta** (¿cuál gota de agua?) → hay que
   inventar una forma nueva de contar: el **volumen de control**.
2. **Se deforma continuamente** → nace la **viscosidad**, que es el
   equivalente fluido de la fricción.
3. **La fuerza actúa distribuida sobre superficies** → nace la **presión**, y
   con ella toda la hidrostática.

Con esas tres ideas puedes: dimensionar una bomba, calcular la fuerza que le
pega un chorro a un álabe, diseñar el circuito hidráulico de un brazo robot,
elegir un sensor de flujo, o estimar el arrastre de un dron.

---

## 1. Mapa del curso

```
                    ┌──────────────────────────────┐
                    │  U1  PROPIEDADES DEL FLUIDO  │  ρ, γ, μ, σ, Pv, Ev
                    │  ¿Qué es y cómo se comporta? │
                    └──────────────┬───────────────┘
                                   │
              ┌────────────────────┴────────────────────┐
              ▼                                         ▼
   ┌─────────────────────┐                  ┌──────────────────────────┐
   │ U2  ESTÁTICA        │                  │ U3  CINEMÁTICA Y         │
   │ El fluido no se     │                  │     ECUACIONES BÁSICAS   │
   │ mueve → sólo presión│                  │ Continuidad · Bernoulli  │
   │ P = P₀ + ρgh        │                  │ Energía · Momentum       │
   └─────────────────────┘                  └────────────┬─────────────┘
                                                         │
        ┌────────────────────┬───────────────────────────┼──────────────┐
        ▼                    ▼                           ▼              ▼
┌───────────────┐  ┌──────────────────┐  ┌────────────────────┐ ┌─────────────┐
│ U4 ANÁLISIS   │  │ U5 FLUJO INTERNO │  │ U6 FLUJO EXTERNO   │ │ U7 TURBO-   │
│ DIMENSIONAL   │  │    (tuberías)    │  │ (capa límite,      │ │  MAQUINARIA │
│ Re, Fr, Ma... │  │ Moody, pérdidas  │  │  arrastre, lift)   │ │ bombas      │
└───────────────┘  └──────────────────┘  └────────────────────┘ └─────────────┘
                                   │                                    │
                                   └────────────────┬───────────────────┘
                                                    ▼
                              ┌───────────────────────────────────────┐
                              │ U8 MEDICIÓN E INSTRUMENTACIÓN         │
                              │ U9 PUENTE A POTENCIA FLUIDA           │
                              │    (hidráulica y neumática, 6° sem)   │
                              └───────────────────────────────────────┘
```

---

## 2. Índice de la guía

| # | Archivo | Contenido | ¿Cuándo leerlo? |
|---|---|---|---|
| 00 | [**Prerrequisitos**](./00-prerrequisitos.md) | Repaso de Cálculo vectorial, EDO, Estática, Dinámica, Termo y Métodos numéricos — **solo lo que se usa aquí** | Antes de todo, o consúltalo cuando te atores |
| 01 | [**Propiedades de los fluidos**](./01-propiedades-de-los-fluidos.md) | Densidad, viscosidad, compresibilidad, tensión superficial, presión de vapor, gas ideal | Semana 1–2 |
| 02 | [**Estática de fluidos**](./02-estatica-de-fluidos.md) | Hidrostática, manometría, fuerzas sobre compuertas, flotación, estabilidad, cuerpo rígido | Semana 3–4 |
| 03 | [**Cinemática y ecuaciones fundamentales**](./03-cinematica-y-ecuaciones-fundamentales.md) | Volumen de control, RTT, continuidad, Bernoulli, energía, cantidad de movimiento | Semana 5–8 ⭐ **la unidad clave** |
| 04 | [**Análisis dimensional y semejanza**](./04-analisis-dimensional-y-semejanza.md) | Teorema Pi de Buckingham, números adimensionales, modelos a escala | Semana 9 |
| 05 | [**Flujo viscoso en tuberías**](./05-flujo-en-tuberias.md) | Reynolds, laminar/turbulento, Darcy–Weisbach, Moody, Colebrook, pérdidas menores, redes | Semana 10–12 ⭐ |
| 06 | [**Flujo externo**](./06-flujo-externo.md) | Capa límite, separación, arrastre, sustentación, perfiles aerodinámicos | Semana 13 |
| 07 | [**Turbomaquinaria**](./07-turbomaquinaria.md) | Bombas centrífugas, curvas, punto de operación, NPSH, cavitación, leyes de afinidad, turbinas | Semana 14–15 |
| 08 | [**Medición e instrumentación**](./08-medicion-e-instrumentacion.md) | Sensores de presión, nivel y caudal; señales 4–20 mA; calibración | Transversal (¡es tu materia, eres mecatrónico!) |
| 09 | [**Puente a potencia fluida**](./09-puente-potencia-fluida.md) | Cilindros, válvulas, neumática — antesala de *Sistemas hidráulicos y neumáticos* (6° sem) | Al final |
| 10 | [**Formulario completo**](./10-formulario.md) | Todas las fórmulas en una hoja, listas para examen | Siempre a la mano |
| 11 | [**Problemas resueltos**](./11-problemas-resueltos.md) | 24 problemas tipo examen, resueltos paso a paso | Después de cada unidad |
| 12 | [**Tablas de propiedades**](./12-tablas-de-propiedades.md) | Agua, aire, aceites, rugosidades, coeficientes K, conversiones | Para resolver problemas |
| 13 | [**Plan de estudio y errores comunes**](./13-plan-de-estudio.md) | Calendario 16 semanas, las 20 trampas más frecuentes, cómo presentar examen | Semana 1 y antes de cada parcial |
| 14 | [**Glosario ES/EN**](./14-glosario.md) | Términos técnicos con su equivalente en inglés | Para leer bibliografía |

### 📄 Guía completa en PDF (para compartir o imprimir)

**[`Analisis-de-Fluidos-Guia-Completa.pdf`](./Analisis-de-Fluidos-Guia-Completa.pdf)** — 245 páginas,
tamaño carta. Todo lo de arriba en un solo archivo: portada, índice general con
números de página, los 16 capítulos y las **30 soluciones en el Apéndice A**
(separadas de los enunciados para que se pueda usar como cuaderno de ejercicios).
Se manda por WhatsApp o correo y funciona sin internet.

> Se genera automáticamente desde estos mismos archivos Markdown.
> Si editas la guía, regenéralo siguiendo [`herramientas/pdf/README.md`](./herramientas/pdf/README.md).

### 🧮 Herramienta interactiva

**En línea:** https://claude.ai/code/artifact/fd0df986-6f68-4f0e-b21d-89bdad527700
**Sin conexión:** [`herramientas/simulador-fluidos.html`](./herramientas/simulador-fluidos.html) — ábrela con doble clic en cualquier navegador.

Diez instrumentos de cálculo:

- Conversor de unidades (presión, caudal, viscosidad, potencia)
- Propiedades del agua y el aire en función de la temperatura
- Presión hidrostática y fuerza sobre compuertas planas
- Bernoulli / Venturi / Pitot
- Número de Reynolds y régimen de flujo
- **Diagrama de Moody interactivo** (resuelve Colebrook por Newton–Raphson)
- Pérdidas en tuberías (mayores + menores) y potencia de bomba
- Punto de operación bomba–sistema
- Semejanza y leyes de afinidad

---

## 3. Cómo usar esta guía

1. **Lee `00-prerrequisitos.md` primero.** Son 30 minutos que te ahorran el
   semestre entero. Ahí está el 100 % de las matemáticas que vas a necesitar,
   re-explicadas sin dar nada por hecho.
2. **Una unidad = una semana de clase.** Lee la teoría, luego haz los problemas
   de esa unidad en `11-problemas-resueltos.md` **tapando la solución**.
3. **Usa el simulador para "sentir" los números.** Mover un deslizador y ver
   cómo el factor de fricción cambia enseña más que memorizar el diagrama.
4. **Los bloques `> 🔗 CONEXIÓN`** te dicen exactamente de qué materia previa
   viene una idea. Si no la recuerdas, está explicada completa en `00`.
5. **Los bloques `> ⚠️ TRAMPA`** son los errores que cuestan puntos. Repásalos
   la noche antes del examen; están todos juntos en `13-plan-de-estudio.md`.

---

## 4. Bibliografía recomendada

| Libro | Para qué sirve |
|---|---|
| **Cengel & Cimbala**, *Mecánica de Fluidos: Fundamentos y Aplicaciones*, McGraw-Hill | El libro base del TecNM. Explicaciones claras, muchas figuras. Es el que más probablemente use tu maestro. |
| **Mott & Untener**, *Mecánica de Fluidos*, Pearson | El más práctico para tuberías y bombas. Ideal si tu curso es muy "de cálculo de sistemas". |
| **White**, *Mecánica de Fluidos*, McGraw-Hill | Más riguroso/matemático. Úsalo cuando quieras entender el *porqué* de una deducción. |
| **Streeter, Wylie & Bedford**, *Mecánica de Fluidos* | Clásico, muy bueno en análisis dimensional y flujo en canales. |
| **Munson, Young & Okiishi**, *Fundamentos de Mecánica de Fluidos* | Excelentes ejemplos resueltos y videos de apoyo. |

**Recursos gratis:** NPTEL (IIT, en inglés, con subtítulos), canal *Fluid
Mechanics 101* en YouTube, y el simulador de esta guía.

---

## 5. Evaluación típica del curso

| Parcial | Unidades | Peso típico |
|---|---|---|
| 1° | U1 Propiedades + U2 Estática | 25–30 % |
| 2° | U3 Ecuaciones fundamentales + U4 Análisis dimensional | 30–35 % |
| 3° | U5 Tuberías + U6/U7 Flujo externo y turbomaquinaria | 35–40 % |

A eso normalmente se le suma un **proyecto integrador** (banco de pruebas de
bomba, medidor de flujo instrumentado, túnel de viento casero, sistema de
riego automatizado…). En `13-plan-de-estudio.md` hay 8 ideas de proyecto que
combinan esta materia con Electrónica analógica y digital del mismo semestre.

---

*Guía elaborada para uso personal de estudio. Verifica siempre los valores de
tablas contra la bibliografía oficial de tu curso antes de un examen.*
