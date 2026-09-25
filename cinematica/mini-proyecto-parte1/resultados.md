# Resultados numericos (generado por `mecanismos.py`)

## Mecanismo a)

- S=1.0 (D), L=2.5 (C), P+Q=1.5+2.0=3.5, S+L=3.5
- Categoria: Caso especial de Grashof (S+L = P+Q), SCCC: doble manivela con punto de cambio (bancada mas corta)
- Rango entrada (C): 360 deg (rotacion completa)
- Rango salida (A): 360 deg (rotacion completa)
- Posiciones (deg): 1: θA=129.4, θB=40.6, θC=100.0; 2: θA=88.3, θB=25.1, θC=70.0; 3: θA=49.7, θB=13.4, θC=40.0

| Eslabon | Δφ12 (°) | Δφ23 (°) | ω12 (rad/s) | ω23 (rad/s) | Vt12 (m/s) | Vt23 (m/s) | at (m/s²) | α (rad/s²) |
|---|---|---|---|---|---|---|---|---|
| A | -41.09 | -38.55 | -1.4342 | -1.3456 | 2.1513 | 2.0184 | -0.2658 | +0.1772 |
| B | -15.49 | -11.79 | -0.5408 | -0.4114 | 1.0816 | 0.8228 | -0.5176 | +0.2588 |
| C | -30.00 | -30.00 | -1.0472 | -1.0472 | 2.6180 | 2.6180 | +0.0000 | +0.0000 |

## Mecanismo b)

- S=1.0 (A), L=3.5 (B), P+Q=2.0+2.5=4.5, S+L=4.5
- Categoria: Caso especial de Grashof (S+L = P+Q), SCRR: manivela-balancin con punto de cambio (eslabon A mas corto)
- Rango entrada (A): 360 deg (rotacion completa)
- Rango salida (C): de 0.0 deg a 113.6 deg (oscila 113.6 deg)
- Posiciones (deg): 1: θA=90.0, θB=12.9, θC=62.9; 2: θA=60.0, θB=8.1, θC=42.9; 3: θA=30.0, θB=3.9, θC=21.7

| Eslabon | Δφ12 (°) | Δφ23 (°) | ω12 (rad/s) | ω23 (rad/s) | Vt12 (m/s) | Vt23 (m/s) | at (m/s²) | α (rad/s²) |
|---|---|---|---|---|---|---|---|---|
| A | -30.00 | -30.00 | -0.5818 | -0.5818 | 0.5818 | 0.5818 | +0.0000 | +0.0000 |
| B | -4.73 | -4.20 | -0.0918 | -0.0814 | 0.3212 | 0.2850 | -0.0402 | +0.0115 |
| C | -19.95 | -21.17 | -0.3870 | -0.4106 | 0.7740 | 0.8213 | +0.0526 | -0.0263 |

## Mecanismo c)

- S=0.5 (B), L=3.0 (A), P+Q=1.5+2.0=3.5, S+L=3.5
- Categoria: Caso especial de Grashof (S+L = P+Q), SRCR: doble balancin con punto de cambio (acoplador mas corto)
- Rango entrada (C): de 0.0 deg a 90.0 deg (oscila 90.0 deg)
- Rango salida (A): de 0.0 deg a 56.2 deg (oscila 56.2 deg)
- Posiciones (deg): 1: θA=54.9, θB=-75.8, θC=80.0; 2: θA=47.3, θB=-51.6, θC=65.0; 3: θA=37.5, θB=-35.9, θC=50.0

| Eslabon | Δφ12 (°) | Δφ23 (°) | ω12 (rad/s) | ω23 (rad/s) | Vt12 (m/s) | Vt23 (m/s) | at (m/s²) | α (rad/s²) |
|---|---|---|---|---|---|---|---|---|
| A | -7.61 | -9.81 | -0.1106 | -0.1427 | 0.3319 | 0.4282 | +0.0803 | -0.0268 |
| B | 24.24 | 15.68 | 0.3525 | 0.2281 | 0.1763 | 0.1141 | -0.0518 | -0.1037 |
| C | -15.00 | -15.00 | -0.2182 | -0.2182 | 0.4363 | 0.4363 | +0.0000 | +0.0000 |

## Mecanismo d)

- S=1.0 (A), L=2.0 (D), P+Q=1.0+2.0=3.0, S+L=3.0
- Categoria: Caso especial de Grashof (S+L = P+Q), tipo S2X: paralelogramo -> doble manivela con puntos de cambio
- Rango entrada (A): 360 deg (rotacion completa)
- Rango salida (C): 360 deg (rotacion completa)
- Posiciones (deg): 1: θA=90.0, θB=0.0, θC=90.0; 2: θA=60.0, θB=-0.0, θC=60.0; 3: θA=30.0, θB=0.0, θC=30.0

| Eslabon | Δφ12 (°) | Δφ23 (°) | ω12 (rad/s) | ω23 (rad/s) | Vt12 (m/s) | Vt23 (m/s) | at (m/s²) | α (rad/s²) |
|---|---|---|---|---|---|---|---|---|
| A | -30.00 | -30.00 | -0.3272 | -0.3272 | 0.3272 | 0.3272 | +0.0000 | +0.0000 |
| B | 0.00 | 0.00 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | +0.0000 | +0.0000 |
| C | -30.00 | -30.00 | -0.3272 | -0.3272 | 0.3272 | 0.3272 | +0.0000 | +0.0000 |

## Mecanismo e)

- S=1.0 (B), L=2.0 (C), P+Q=1.5+2.0=3.5, S+L=3.0
- Categoria: Grashof (S+L < P+Q), GRCR: doble balancin Grashof (el acoplador gira 360 deg)
- Rango entrada (A): de 29.0 deg a 117.2 deg (oscila 88.2 deg)
- Rango salida (C): de 62.8 deg a 151.0 deg (oscila 88.2 deg)
- Posiciones (deg): 1: θA=80.0, θB=1.4, θC=94.4; 2: θA=70.0, θB=6.5, θC=84.9; 3: θA=60.0, θB=12.1, θC=76.2

| Eslabon | Δφ12 (°) | Δφ23 (°) | ω12 (rad/s) | ω23 (rad/s) | Vt12 (m/s) | Vt23 (m/s) | at (m/s²) | α (rad/s²) |
|---|---|---|---|---|---|---|---|---|
| A | -10.00 | -10.00 | -0.0793 | -0.0793 | 0.1587 | 0.1587 | +0.0000 | +0.0000 |
| B | 5.07 | 5.65 | 0.0402 | 0.0449 | 0.0402 | 0.0449 | +0.0021 | +0.0021 |
| C | -9.48 | -8.72 | -0.0752 | -0.0692 | 0.1505 | 0.1384 | -0.0055 | +0.0027 |
