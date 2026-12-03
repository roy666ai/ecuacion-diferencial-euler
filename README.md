# Ecuación diferencial separable: solución analítica y método de Euler

## Descripción del problema

Este proyecto resuelve la ecuación diferencial ordinaria separable:

\[
\frac{dy}{dt}=y, \qquad y(0)=1
\]

Se busca obtener la solución exacta mediante separación de variables y aproximar la solución numéricamente con el método de Euler en el intervalo \(t \in [0,1]\), usando un paso \(h=0.2\).

## 1. Solución analítica

Partimos de:

\[
\frac{dy}{dt}=y
\]

Separamos las variables:

\[
\frac{1}{y}\,dy=dt
\]

Integramos ambos lados:

\[
\int \frac{1}{y}\,dy=\int dt
\]

\[
\ln|y|=t+C
\]

Despejamos \(y\):

\[
y=Ce^t
\]

Aplicamos la condición inicial \(y(0)=1\):

\[
1=Ce^0 \Rightarrow C=1
\]

Por tanto, la solución exacta es:

\[
\boxed{y(t)=e^t}
\]

## 2. Método numérico de Euler

La fórmula de Euler explícito es:

\[
y_{n+1}=y_n+h f(t_n,y_n)
\]

En este problema \(f(t,y)=y\), así que:

\[
y_{n+1}=y_n+0.2y_n
\]

Se inicia con \(t_0=0\), \(y_0=1\), y se realizan cinco pasos hasta llegar a \(t=1\).

## 3. Resultados

| t | Euler | Solución exacta \(e^t\) | Error absoluto |
|---:|---:|---:|---:|
| 0.0 | 1.00000000 | 1.00000000 | 0.00000000 |
| 0.2 | 1.20000000 | 1.22140276 | 0.02140276 |
| 0.4 | 1.44000000 | 1.49182470 | 0.05182470 |
| 0.6 | 1.72800000 | 1.82211880 | 0.09411880 |
| 0.8 | 2.07360000 | 2.22554093 | 0.15194093 |
| 1.0 | 2.48832000 | 2.71828183 | 0.22996183 |

La aproximación de Euler es menor que la solución exacta en los puntos calculados. El error aumenta a medida que avanzamos en el intervalo, lo cual es esperable con este método y este tamaño de paso.

## 4. Requisitos

- Python 3.8 o superior.
- No se necesitan librerías externas; se utiliza el módulo `math`, incluido en Python.

## 5. Cómo ejecutar el programa

1. Descarga o clona este repositorio.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta:

```bash
python main.py
```

El programa mostrará una tabla con el valor aproximado por Euler, el valor exacto y el error absoluto.

## 6. Estructura del repositorio

```text
ecuacion-diferencial-euler/
├── main.py
└── README.md
```
