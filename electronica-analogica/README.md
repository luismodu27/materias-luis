# Electrónica Analógica — Guía completa

**Clave TecNM:** MTJ-1011 · **SATCA:** 4-2-6 (4 h teoría, 2 h práctica, 6 créditos)
**Carrera:** Ingeniería Mecatrónica · **Semestre:** 5º

**Objetivo general del curso (textual del programa oficial):**
> *Analizar, simular y aplicar los dispositivos semiconductores básicos en el diseño de circuitos electrónicos utilizados en los sistemas mecatrónicos.*

---

## Formatos disponibles

| Formato | Archivo | Para qué sirve |
|---|---|---|
| **Página web** | [`guia-web.html`](guia-web.html) | Un solo archivo, sin internet ni dependencias. Buscador, navegación por capítulos, tema claro/oscuro, se lee en el celular. **El más cómodo para compartir.** |
| **PDF** | [`Electronica-Analogica-MTJ-1011.pdf`](Electronica-Analogica-MTJ-1011.pdf) | 245 páginas. Para imprimir, anotar a mano o mandar por WhatsApp/correo. |
| **Markdown** | Los archivos `.md` de este directorio | La fuente. GitHub la renderiza con fórmulas y tablas. |

Los tres tienen **exactamente el mismo contenido**: la web y el PDF se generan
desde los `.md` con `build.py`, así que basta editar el Markdown y volver a
correrlo:

```bash
pip install markdown latex2mathml
python3 electronica-analogica/build.py
```

---

## Índice

| # | Archivo | Contenido |
|---|---|---|
| 00 | [Cómo usar la guía y plan de 16 semanas](00-como-usar-y-plan.md) | Mapa mental de la materia, plan semanal, cómo se conecta con lo que ya cursaste y con lo que viene |
| 01 | [Prerrequisitos explicados desde cero](01-prerrequisitos.md) | Kirchhoff, Thévenin, RMS, fasores, dB, Bode, transitorios RC, linealización. **Nada se da por hecho** |
| 02 | [Unidad 1 — Dispositivos semiconductores y diodos](02-u1-semiconductores-y-diodos.md) | Física del silicio, unión PN, ecuación de Shockley, modelos, recta de carga, tipos de diodos, hojas de datos |
| 03 | [Unidad 2 — Fuentes lineales de alimentación](03-u2-fuentes-lineales.md) | Transformador, rectificadores, filtro capacitivo, rizo, Zener, 78xx/79xx/LM317, diseño de fuente dual y su PCB |
| 04 | [Unidad 3a — Transistor bipolar (BJT)](04-u3-bjt.md) | Física, curvas, regiones, todas las polarizaciones, interruptor, pequeña señal, EC/CC/BC, respuesta en frecuencia |
| 05 | [Unidad 3b — Transistor de efecto de campo (FET)](05-u3-fet.md) | JFET, MOSFET D y E, polarización, $g_m$, SC/DC/GC, MOSFET de potencia y PWM |
| 06 | [Unidad 3c — Multietapa, Darlington, diferencial y optoacopladores](06-u3-multietapa-diferencial-opto.md) | Acoplamiento, cascada, cascode, Darlington, par diferencial, CMRR, optoaisladores y optointerruptores |
| 07 | [Unidad 4 — Amplificadores operacionales](07-u4-amplificadores-operacionales.md) | AO ideal y real, tierra virtual, todas las configuraciones, convertidores V-I, I-V, V-F, F-V, filtros, osciladores |
| 08 | [Formulario completo](08-formulario.md) | Todas las fórmulas del curso en una sola hoja, con condiciones de validez |
| 09 | [Problemario](09-problemario.md) | Problemas resueltos paso a paso + problemas propuestos con respuesta |
| 10 | [Laboratorio, simulación y hojas de datos](10-laboratorio-simulacion-datasheets.md) | Prácticas oficiales, LTspice/Falstad/Multisim, uso de instrumentos, cómo leer un datasheet, errores clásicos |

---

## Temario oficial (resumen)

**Unidad 1 — Dispositivos semiconductores**
1.1 Materiales semiconductores (intrínsecos, extrínsecos tipo N y P) · 1.2 Diodos: características generales (tensión umbral, corriente máxima, corriente inversa de saturación, corriente superficial de fuga, tensión de ruptura, efecto avalancha, efecto Zener) y tipos (rectificador, LED, fotodiodo, Schottky, Zener, varicap, láser, PIN) · 1.3 Parámetros y características eléctricas: hoja de datos y pruebas con voltímetro, óhmetro y osciloscopio.

**Unidad 2 — Fuentes lineales de alimentación**
2.1 Transformador reductor · 2.2 Rectificador de media onda y onda completa · 2.3 Etapa de filtración y voltaje de rizo · 2.4 Etapa de regulación con Zener y con circuitos integrados · 2.5 Diseño y construcción en circuito impreso de una fuente de poder.

**Unidad 3 — Transistor bipolar (BJT) y de efecto de campo (FET)**
3.1 BJT: construcción interna y polarización, configuraciones BC/EC/CC, circuitos de polarización, como amplificador, como interruptor, parámetros y hojas de datos · 3.2 FET: construcción, polarización, parámetros · 3.3 Sistemas multietapa: circuitos mixtos BJT-FET, Darlington, amplificador diferencial · 3.4 Optotransistores: optoaisladores con salida a transistor / Darlington / compuerta lógica, optointerruptores reflectivos y de ranura.

**Unidad 4 — Amplificadores operacionales**
4.1 AO ideal · 4.2 Esquema interno · 4.3 Parámetros: CMRR, tensión de offset, corrientes de polarización, tierra virtual · 4.4 Circuitos básicos: inversor, no inversor, comparador, sumador, restador, integrador y diferenciador · 4.5 Convertidores: V→I, I→V, V→F, F→V.

> **Nota:** la guía cubre el 100 % del temario oficial y además marca con la
> etiqueta **[Extra]** los temas que casi todos los profesores agregan
> (análisis de pequeña señal formal, respuesta en frecuencia, filtros activos,
> osciladores, clases de amplificadores de potencia, 555). Si tu profesor no los
> pide, siguen siendo los que más te van a servir en Mecatrónica y en las
> materias de 6º y 7º semestre.

---

## Bibliografía oficial y la que realmente conviene

**Del programa oficial:**
- Boylestad & Nashelsky, *Electrónica: teoría de circuitos y dispositivos electrónicos*, Pearson. ← **el libro base del curso**
- Malvino & Bates, *Principios de electrónica*, McGraw-Hill. ← el más fácil de leer
- Sedra & Smith, *Circuitos microelectrónicos*, Oxford. ← el más riguroso
- Coughlin & Driscoll, *Amplificadores operacionales y circuitos integrados lineales*, Prentice Hall. ← el mejor para la Unidad 4
- Schilling & Belove, *Circuitos electrónicos*; Savant, Roden & Carpenter, *Diseño electrónico*.

**Recomendación práctica de uso:**
| Unidad | Lee primero | Profundiza en | Problemas |
|---|---|---|---|
| 1 y 2 | Malvino cap. 2–4 | Boylestad cap. 1–2 | Boylestad |
| 3 (BJT) | Malvino cap. 6–9 | Boylestad cap. 3–5 | Boylestad cap. 4–5 |
| 3 (FET) | Boylestad cap. 6–7 | Sedra cap. 5 | Boylestad cap. 7 |
| 4 | Coughlin completo | Boylestad cap. 10–11 | Coughlin |

**Hojas de datos (fuente primaria, gratis):** [alldatasheet.com](https://www.alldatasheet.com), [octopart.com](https://octopart.com), y los sitios de Texas Instruments, ON Semiconductor, Vishay, Nexperia.

---

## Fuente del temario

- [Programa oficial MTJ-1011 — Electrónica Analógica, Ingeniería Mecatrónica (TecNM, campus Zacapoaxtla)](https://zacapoaxtla.tecnm.mx/Documentos/OfertaAcademica/IngMeca/MTJ-1011-Electronica-Analogica.pdf)
- [Programa MTJ-1011 — TecNM campus Tlalnepantla](https://www.tlalnepantla.tecnm.mx/archivo/carreras/MEC/temarios/MTJ-1011.pdf)
- [Programa MTJ-1011 — Instituto Tecnológico de Hermosillo](https://ith.mx/documentos/reticulas/mecatronica/5/Electr%C3%B3nica%20Anal%C3%B3gica.pdf)
