# Estática — guía completa

Guía de estudio de la materia **Estática** (3<sup>er</sup> semestre, Ingeniería Mecatrónica, TecNM),
escrita de forma autocontenida: no da por sabido nada de las materias previas y reconstruye
cada herramienta matemática en el momento en que hace falta.

Hay dos formatos del **mismo** contenido:

| Archivo | Para qué sirve |
|---|---|
| [`guia-estatica.pdf`](guia-estatica.pdf) | **Para compartir e imprimir.** 96 páginas, índice con números de página, marcadores de navegación, texto seleccionable. Se abre en cualquier celular o computadora, sin internet. Los tres simuladores aparecen como figuras fijas con sus valores de ejemplo, acompañadas de un enlace y un código QR a la versión viva. |
| [`guia-estatica.html`](guia-estatica.html) | **Para estudiar en pantalla.** Idéntico contenido, más los tres simuladores funcionando: mueves los controles y las figuras se redibujan. Un solo archivo, se abre con doble clic. |

## Contenido

| Módulo | Tema |
|---:|---|
| 00 | Idealizaciones, leyes de Newton, unidades SI, cifras significativas |
| 01 | Vectores: paralelogramo, componentes 2D y 3D, cosenos directores, vector posición, producto punto y producto cruz |
| 02 | Equilibrio de la partícula: diagrama de cuerpo libre, cables, resortes, poleas, 2D y 3D |
| 03 | Momento de una fuerza: escalar, vectorial, Varignon, momento respecto a un eje, par de fuerzas |
| 04 | Sistemas equivalentes: transmisibilidad, sistema fuerza-par, reducción, cargas distribuidas |
| 05 | Equilibrio del cuerpo rígido: reacciones 2D y 3D, miembros de dos y tres fuerzas, determinación estática |
| 06 | Armaduras: método de los nodos, miembros de fuerza cero, método de las secciones |
| 07 | Bastidores y máquinas: desmembrar, tercera ley, ventaja mecánica |
| 08 | Fuerzas internas: N, V, M; diagramas de cortante y momento; relaciones diferenciales |
| 09 | Fricción: leyes de Coulomb, ángulo de reposo, volteo vs deslizamiento, cuñas, tornillos, bandas |
| 10 | Centroides y momentos de inercia: integración, cuerpos compuestos, ejes paralelos, presión de fluidos |
| 11 | Trabajo virtual y estabilidad |

Además: 25 ejemplos resueltos paso a paso, 38 problemas propuestos con respuesta,
3 herramientas interactivas (resultante de fuerzas, diagramas V y M, plano inclinado con
fricción), un formulario de una página y una autoevaluación de 12 preguntas.

## Verificación

Los 481 resultados numéricos de la guía (pasos de los ejemplos, respuestas de los problemas,
fórmulas del formulario, clave de la autoevaluación y geometría de las figuras) se recalcularon
de forma independiente y cada discrepancia se verificó por segunda vez antes de corregirla.

## Notas técnicas

El HTML es un solo archivo sin dependencias externas: tipografía (Bitstream Charter incrustada
como WOFF2 subseteado), diagramas SVG hechos a mano y simuladores van todos dentro. Se adapta
al tema claro/oscuro del sistema y es responsivo.

El PDF se genera a partir de las mismas fuentes, en tamaño carta, con las figuras de los
simuladores capturadas en su estado inicial.
