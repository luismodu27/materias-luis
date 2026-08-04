# Plan de estudio, errores frecuentes y checklist de examen

---

## Parte 1 — Ruta de 16 semanas

Está alineada con el orden típico del temario TecNM. Ajústala si tu profesor va en otro
orden — el contenido de cada módulo es independiente una vez que dominas el Módulo 0.

| Semana | Qué estudiar | Meta concreta |
|---|---|---|
| **1** | [Módulo 0](00-prerrequisitos.md) §0.1–§0.3 | Resolver un circuito trifásico Y y Δ sin dudar del $\sqrt3$ |
| **2** | [Módulo 0](00-prerrequisitos.md) §0.4–§0.6 | Explicar con tus palabras por qué $e=BLv$ y $F=BiL$ implican conversión perfecta |
| **3** | [Unidad 1](01-circuitos-magneticos.md) §1.1–§1.4 | Resolver el Ejemplo 1.1 de memoria, incluyendo el % del entrehierro |
| **4** | [Unidad 1](01-circuitos-magneticos.md) §1.5–§1.10 | Separar pérdidas $P_h$ y $P_e$ · calcular la fuerza de un electroimán |
| **5** | [Unidad 2](02-transformadores.md) §2.1–§2.6 | Deducir $E=4.44fN\Phi$ sin ver · referir impedancias sin equivocarte de sentido |
| **6** | [Unidad 2](02-transformadores.md) §2.7–§2.9 | Hacer el Ejemplo 2.3 completo en 20 min |
| **7** | [Unidad 2](02-transformadores.md) §2.10–§2.14 | 📝 **Examen U1–U2** |
| **8** | [Unidad 3](03-maquinas-cd.md) §3.1–§3.6 | Explicar el conmutador y la reacción de inducido |
| **9** | [Unidad 3](03-maquinas-cd.md) §3.7–§3.12 | Trazar de memoria las curvas $\tau$-$n$ de shunt y serie |
| **10** | [Unidad 4](04-maquinas-sincronas.md) §4.1–§4.6 | **Demostrar el campo giratorio** (§4.3) en hoja en blanco |
| **11** | [Unidad 4](04-maquinas-sincronas.md) §4.7–§4.12 | Explicar las curvas V y el condensador síncrono |
| **12** | [Unidad 5](05-maquinas-induccion.md) §5.1–§5.6 | Hacer el Ejemplo 5.6 completo en 25 min |
| **13** | [Unidad 5](05-maquinas-induccion.md) §5.7–§5.11 | Calcular $\tau_{max}$ y $s_{max}$ · comparar métodos de arranque |
| **14** | [Unidad 5](05-maquinas-induccion.md) §5.12–§5.14 + [Unidad 6](06-motores-especiales.md) §6.1–§6.4 | 📝 **Examen U3–U5** |
| **15** | [Unidad 6](06-motores-especiales.md) §6.5–§6.8 | Dimensionar un accionamiento completo (R30) |
| **16** | [Formulario](07-formulario.md) + [30 problemas](08-problemas-resueltos.md) | 📝 **Examen final / proyecto** |

### Cómo estudiar cada módulo (método de 4 pasos)

1. **Lee la sección sin lápiz.** Solo para entender la idea. No te atores en las fórmulas.
2. **Vuelve con lápiz y rehaz las demostraciones marcadas 📐.** Si no la puedes rehacer, no
   la entendiste — vuelve al paso 1.
3. **Haz los ejemplos tapando la solución.** Compara y anota **dónde** te equivocaste, no
   solo que te equivocaste.
4. **Haz los problemas propuestos.** Si algo no sale, pregúntame en este chat con tu
   procedimiento — así te digo dónde está el error, no solo el resultado.

---

## Parte 2 — Los 20 errores que más se cometen

Están ordenados por frecuencia real en exámenes. Si evitas estos 20, subes una letra
completa de calificación.

### De fundamentos

1. 🔴 **Meter rpm en $P=\tau\omega$.** La fórmula exige **rad/s**. Si tu resultado sale ~9.5
   veces más grande de lo esperado, es esto.
2. 🔴 **Sumar magnitudes de fasores.** $100\angle0^\circ+100\angle90^\circ=141.4$, no 200.
3. 🔴 **Confundir valor pico con eficaz.** Todo dato de placa es **eficaz**.
4. 🔴 **Restar 30° otra vez en $P=\sqrt3V_LI_L\cos\varphi$.** El $\sqrt3$ ya se comió el
   desfase línea-fase. El $\varphi$ es el **de la impedancia de fase**.
5. 🔴 **Dar un fp sin decir "atrasado" o "adelantado".** Es respuesta incompleta.
6. 🔴 **Olvidar el conjugado en $\mathbf S=\mathbf V\mathbf I^*$.** Sale el signo de $Q$ al revés.

### De circuitos magnéticos

7. 🔴 **Usar $\mu_r$ constante cuando el problema da una curva B-H.** Si te dan la curva es
   porque la quieren usada.
8. 🔴 **Aceptar $B>2$ T sin sospechar.** Ningún material comercial pasa de ~2.2 T. Si te sale
   4 T, el núcleo **está saturado** y tu $\mu_r$ ya no vale.
9. 🔴 **Despreciar el entrehierro.** Suele llevarse el 80–97 % de la fmm.

### De transformadores

10. 🔴 **Multiplicar la corriente por $a$ en vez de dividirla.** El voltaje va directo, la
    corriente al revés.
11. 🔴 **Confundir $P_{oc}$ con pérdidas de cobre y $P_{sc}$ con pérdidas de núcleo.** Es
    exactamente al revés: vacío → núcleo, corto → cobre.
12. 🔴 **No referir los parámetros al mismo lado** cuando las pruebas se hicieron en lados
    distintos.
13. 🔴 **Escalar las pérdidas del núcleo con la carga.** Son constantes. Y las de cobre van
    con $x^2$, no con $x$.

### De máquinas de CD

14. 🔴 **Poner mal el signo en $V_T=E_A\pm I_AR_A$.** Motor: $E_A<V_T$. Generador: $E_A>V_T$.
15. 🔴 **Olvidar que $I_L=I_A+I_F$ en un motor shunt.** El par se calcula con $I_A$, no con $I_L$.
16. 🔴 **No verificar que $E_AI_A=\tau\omega$.** Es tu control de calidad gratuito.

### De máquinas de CA

17. 🔴🔴 **Dividir $P_{AG}$ entre $\omega$ en vez de $\omega_s$** para el par inducido de un
    motor de inducción. **Es el error #1 de la unidad 5.**
18. 🔴 **Restar las pérdidas rotacionales antes de $P_{conv}$.** El orden es
    $P_{AG}\to P_{conv}=(1-s)P_{AG}\to P_{sal}=P_{conv}-P_{rot}$.
19. 🔴 **Creer que $\tau_{max}$ depende de $R_2'$.** **No depende.** Solo $s_{max}$ depende.
20. 🔴 **Olvidar que $\tau\propto V^2$** en un motor de inducción. A 90 % de voltaje queda
    81 % del par.

---

## Parte 3 — Checklist antes de entregar un examen

Marca mentalmente estos 8 puntos en cada problema:

- [ ] **¿Las unidades son coherentes?** (rad/s, no rpm, en $P=\tau\omega$)
- [ ] **¿El resultado es físicamente sensato?** Compara con la tabla de valores típicos del
      [formulario](07-formulario.md): $B<1.8$ T, $\eta$ entre 85 y 99 %, $s<0.05$, fp entre
      0.7 y 0.95, $\delta<40^\circ$…
- [ ] **¿Cierra el balance de potencia?** $P_{ent}=P_{sal}+\sum P_{\text{pérdidas}}$
- [ ] **¿Cierra la conversión?** $E_AI_A=\tau\omega$ (CD) o $P_{AG}=\tau_{ind}\omega_s$ (inducción)
- [ ] **¿Puse el "atrasado / adelantado"** en todo factor de potencia?
- [ ] **¿Multipliqué por 3** donde el problema es trifásico?
- [ ] **¿Usé $V_\phi$ o $V_L$** donde correspondía?
- [ ] **¿Escribí las unidades en la respuesta final?** (Muchos profesores lo penalizan.)

---

## Parte 4 — Prácticas de laboratorio típicas y qué esperar

| Práctica | Qué vas a medir | Qué debe salir | Errores típicos de laboratorio |
|---|---|---|---|
| **Curva B-H / histéresis** | $V$ integrado vs $I$ en osciloscopio | lazo cerrado, $B_r$ y $H_c$ visibles | mala integración RC; escalas mal calibradas |
| **Transformador: vacío y corto** | $V$, $I$, $P$ en ambas pruebas | $Z_{pu}$ entre 2 y 10 % | 🔴 aplicar voltaje pleno en la prueba de corto |
| **Transformador: regulación** | $V_2$ con carga R, RL, RC | RV positiva con RL, **negativa con RC** | no medir el fp real de la carga |
| **Polaridad y banco trifásico** | voltaje entre terminales | aditiva o sustractiva | conectar sin verificar polaridad → chispazo |
| **Generador de CD: curva de magnetización** | $E_A$ vs $I_F$ a $n$ constante | curva con codo | no mantener las rpm constantes |
| **Motor de CD: control de velocidad** | $n$ vs $V_T$ y vs $I_F$ | dos zonas (par cte / potencia cte) | 🔴 abrir el campo con el motor en marcha |
| **Sincronización de alternador** | lámparas / sincronoscopio | apagado simultáneo | cerrar fuera de sincronismo → golpe brutal |
| **Motor síncrono: curvas V** | $I_A$ vs $I_F$ a $P$ constante | familia de "V" con mínimo en fp=1 | no mantener la carga constante |
| **Motor de inducción: 3 pruebas** | CD, vacío, rotor bloqueado | parámetros del circuito equivalente | 🔴 no corregir la reactancia por frecuencia |
| **Motor de inducción: curva $\tau$-$n$** | freno Prony o dinamómetro | pico a $s\approx0.2$ | no dejar enfriar entre corridas |
| **Arranque Y-Δ** | corriente y par en ambos | Y da 1/3 de ambos | conmutar antes de tiempo |

> ⚠️ **Seguridad de laboratorio, tres reglas que no se negocian:**
> 1. **Nunca abras el secundario de un TC energizado** (§2.12).
> 2. **Nunca abras el campo de un motor shunt en marcha** (§3.9.2).
> 3. **Nunca arranques un motor serie sin carga acoplada** (§3.8.2).
> Las tres pueden causar daño al equipo o a las personas.

---

## Parte 5 — Bibliografía (con qué es bueno cada libro)

| Libro | Fortaleza | Cuándo usarlo |
|---|---|---|
| **Chapman — *Máquinas Eléctricas*** (5.ª ed., McGraw-Hill) | 🏆 **El estándar en TecNM.** Explicaciones claras, muchísimos ejemplos numéricos | **Tu libro principal.** Los ejemplos de esta guía siguen su estilo |
| **Fitzgerald, Kingsley & Umans — *Electric Machinery*** | Riguroso, deducciones completas, conversión de energía a fondo | Cuando quieras la demostración formal de algo |
| **Wildi — *Máquinas Eléctricas y Sistemas de Potencia*** | Enfoque **práctico e industrial**, mucho de aplicación real | Para la parte de arranque, protecciones y VFD |
| **Sen — *Principles of Electric Machines and Power Electronics*** | Une máquinas con electrónica de potencia | Para VFD, FOC y drives |
| **Krishnan — *Electric Motor Drives*** | Control de motores a nivel profesional | Si te metes a fondo en §6 y control |
| **Hughes — *Electric Motors and Drives*** | Explicaciones **intuitivas**, casi sin matemáticas | Cuando algo "no te hace clic" conceptualmente |
| **NEMA MG-1 / NOM-001-SEDE** | Normativa real | Placas, clases, instalación |

---

## Parte 6 — Ideas de proyecto (útiles para Taller de Investigación II)

Estas son ideas donde Máquinas Eléctricas se cruza con tus otras materias del semestre:

| Proyecto | Materias que integra | Alcance |
|---|---|---|
| **Banco de pruebas de motor de CD con control PID de velocidad** | Máq. Eléctricas + Electrónica Digital + Control | Puente H + encoder + Arduino/STM32; medir la curva $\tau$-$n$ real |
| **Caracterizador automático de transformadores** | Máq. Eléctricas + Electrónica Analógica + Metrología | Medir $V$, $I$, $P$ y calcular el circuito equivalente automáticamente |
| **Medidor de calidad de energía y factor de potencia** | Máq. Eléctricas + Electrónica Digital | Sensores de corriente Hall + cálculo de $P$, $Q$, fp, THD |
| **Control V/f de un motor de inducción con inversor propio** | Máq. Eléctricas + Electrónica de Potencia | Reto alto, pero es *el* proyecto que impresiona |
| **Selección y validación del accionamiento de un brazo robótico** | Máq. Eléctricas + Mecanismos + Dinámica | Modelo de inercias, perfil de movimiento, $\tau_{RMS}$, verificación experimental |
| **Análisis energético de una bomba: estrangulación vs VFD** | Máq. Eléctricas + Análisis de Fluidos | Medir consumo real y calcular el retorno de inversión |
| **Diagnóstico de fallas de motores por análisis de corriente (MCSA)** | Máq. Eléctricas + Estadística + Programación | FFT de la corriente para detectar barras rotas y desalineación |
| **Generador de imanes permanentes impreso en 3D** | Máq. Eléctricas + Procesos de Fabricación + Materiales | Diseñar, imprimir, bobinar y caracterizar |

---

## Parte 7 — Qué pedirme en este chat

Este chat es **exclusivo de Máquinas Eléctricas**. Algunas peticiones que puedo resolverte:

**Para entender**
- "Explícame §4.3 con otra analogía, no le entendí"
- "¿Por qué el par máximo no depende de $R_2$? Explícamelo de otra forma"
- "Hazme un resumen de la unidad 5 en una página"
- "Explícame esto como si tuviera 12 años" ← petición completamente válida

**Para practicar**
- "Ponme 10 problemas nuevos de transformadores, nivel examen"
- "Hazme un examen simulacro de las unidades 1 y 2 con tiempo"
- "Revisa mi solución de este problema" (foto o texto de tu procedimiento)
- "Dame problemas solo de lo que suelo equivocarme"

**Herramientas interactivas**
- "Hazme una herramienta interactiva de la curva par-velocidad del motor de inducción, donde
  pueda mover $R_2$, el voltaje y ver qué pasa"
- "Hazme una calculadora del circuito equivalente del transformador a partir de las pruebas"
- "Simula el arranque Y-Δ contra el DOL y muéstrame las corrientes"
- "Hazme un visualizador del campo magnético giratorio"

**Para el laboratorio y la práctica**
- "¿Cómo interpreto estos resultados de mi práctica?" (pásame los datos)
- "Ayúdame a escoger el motor para este mecanismo" (dame la carga y el perfil)
- "Léeme esta placa de datos" (foto)

**Para el examen**
- "Prepárame un repaso de 1 hora para el examen de la unidad 3"
- "¿Qué es lo más probable que venga en el examen de máquinas síncronas?"

---

**Anterior:** [← Glosario y placa de datos](09-glosario-y-placa-de-datos.md) ·
**Inicio:** [README](README.md)
