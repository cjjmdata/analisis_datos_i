"""Arma la plantilla de Colab de la actividad 2 del portafolio: ver y resumir.

Cada alumno guarda una copia en su Drive y entrega esa copia. La sección 1 recoge
de la actividad 1 la ficha, la pregunta y el código de lectura, ya corregidos;
después vienen las secciones 2.0 a 2.10. Sigue el orden y la numeración de
`prompts/a02_ver-y-resumir/02_actividad_brightspace.md`.

Solo viene escrito el código que el enunciado marca como "Se da hecho". Las celdas
protagonistas llevan un comentario con lo que se calcula y quedan para el alumno.

Uso: python scripts/arma_plantilla_a02.py
"""

import json
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent

A02 = [
    ("md", """# A2 · Ver y resumir mi base

**Nombre:**

**Carrera:**

---

**Antes de empezar:** Entorno de ejecución → Cambiar tipo de entorno de ejecución
→ **R**, y después Archivo → Guardar una copia en Drive. Trabaja y entrega esa
copia.

Las indicaciones completas de cada sección están en la actividad de Brightspace.

**Dos nombres que cambias por los tuyos.** El código usa `tu_variable` para tu
variable numérica y `tu_grupo` para tu variable categórica. Con Editar → **Buscar
y reemplazar** cámbialos por los nombres de tus columnas. Si tu base es una serie
de tiempo, `tu_variable` es `variacion` y `tu_grupo` es `anio` o `decada`.

Las celdas de texto con *Escribe aquí* son las que contestas."""),

    # 0 y 1 ----------------------------------------------------------------------
    ("md", """## 0 · Paquetes

La primera celda revisa qué paquetes faltan en la máquina de Colab y solo instala
esos. Se corre siempre al abrir el cuaderno."""),
    ("code", """paquetes <- c("tidyverse", "readxl", "haven")

faltantes <- paquetes[!paquetes %in% rownames(installed.packages())]
if (length(faltantes) > 0) install.packages(faltantes)

library(tidyverse)
library(readxl)   # archivos de Excel
library(haven)    # archivos de SPSS y Stata"""),
    ("md", """## 1 · Tu base

Copia de tu actividad 1 la ficha, la pregunta y la unidad de observación, con las
correcciones de la retroalimentación.

| | |
|---|---|
| **Fuente** | *Escribe aquí* |
| **Archivo** (nombre exacto, con extensión) | *Escribe aquí* |
| **Dirección del archivo que lee tu código** | *Escribe aquí* |
| **Fecha en que lo descargaste** | *Escribe aquí* |

**Tu pregunta:** *Escribe aquí.*

**Unidad de observación:** *Escribe aquí qué representa cada renglón de tu base.*

Pega en la celda siguiente el código con que leíste tu base en la actividad 1,
con las correcciones. La base se guarda en el objeto **`serie`**."""),
    ("code", """# Lectura de tu base

"""),
    ("md", """**Solo si tu base es del Banco Mundial con todos los países (caso B).** Esta celda
sustituye a la anterior: deja vacía la celda de lectura. Cambia `NY.GDP.PCAP.CD`
por el código de tu indicador, `SP.POP.TOTL` por el de tu peso, y `2024` por el
año que elijas. Si tu base es otra, borra esta celda."""),
    ("code", """library(readxl)

download.file("https://api.worldbank.org/v2/en/indicator/NY.GDP.PCAP.CD?downloadformat=excel",
              "indicador.xls", mode = "wb")
download.file("https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=excel",
              "peso.xls", mode = "wb")

# Solo países: en la hoja de metadatos, los agregados regionales no tienen región
regiones <- read_excel("indicador.xls", sheet = "Metadata - Countries") |>
  filter(!is.na(Region)) |>
  select(iso = `Country Code`, region = Region)

peso <- read_excel("peso.xls", skip = 3) |>
  select(iso = `Country Code`, peso = `2024`)

serie_orig <- read_excel("indicador.xls", skip = 3)

serie <- serie_orig |>
  select(pais = `Country Name`, iso = `Country Code`, valor = `2024`) |>
  inner_join(regiones, by = "iso") |>
  left_join(peso, by = "iso")

nrow(serie_orig) - nrow(serie)   # renglones que no son países"""),
    ("code", """glimpse(serie)"""),

    # 2.0 ------------------------------------------------------------------------
    ("md", """## 2.0 · Correcciones a la actividad 1

*Escribe aquí una línea por cada corrección que hiciste por la retroalimentación
de la actividad 1. Si no hubo nada que corregir, escríbelo.*

Revisa estos seis puntos:

| Punto | ¿Lo revisaste? |
|---|---|
| La ficha completa: fuente, archivo, dirección del archivo y fecha de descarga | *Escribe aquí* |
| Tu código lee el archivo original, sin Google Sheets ni un Excel editado | *Escribe aquí* |
| Ningún token en el cuaderno | *Escribe aquí* |
| La base completa: `nrow()` y `tail()` contra lo que publica la fuente | *Escribe aquí* |
| El significado de cada variable, copiado de la fuente con la cita | *Escribe aquí* |
| La unidad de observación, precisa | *Escribe aquí* |"""),
    ("code", """# La base completa: compara con el número de renglones que publica la fuente
nrow(serie)
tail(serie)"""),

    # 2.1 ------------------------------------------------------------------------
    ("md", """## 2.1 · Preparación

Las celdas marcadas con **Solo si** van primero, porque crean columnas que usan
las demás. Si no corresponden a tu base, bórralas."""),
    ("md", """### Solo si tu base es una serie de tiempo

Cambia `fecha` y `valor` por los nombres de tus columnas, y `ymd()` por la función
que corresponda a cómo viene escrita tu fecha. Si tu serie ya es una tasa, como la
inflación, trabaja con ella tal como viene y borra esta celda."""),
    ("code", """serie <- serie |>
  mutate(fecha = ymd(fecha)) |>
  arrange(fecha) |>
  mutate(variacion = (valor / lag(valor) - 1) * 100,   # % contra el periodo anterior
         anio = factor(year(fecha)))

valor_inicial <- first(serie$valor)   # primer valor de la serie, para 2.6

# Si tu serie es anual, agrupa por década:
# serie <- mutate(serie, decada = factor(floor(year(fecha) / 10) * 10))"""),
    ("md", """Si tu base trae varias series en columnas, júntalas primero en una sola. Borra
esta celda si tu base trae una sola serie."""),
    ("code", """serie <- serie |>
  pivot_longer(-fecha, names_to = "componente", values_to = "indice") |>
  arrange(componente, fecha) |>
  mutate(variacion = (indice / lag(indice) - 1) * 100, .by = componente)"""),
    ("md", """### Todas las bases

Quédate con las columnas que vas a usar y ajusta los tipos con `factor()` o con
`ymd()`, `dmy()` o `mdy()`. En una serie de tiempo conserva también `fecha` y
`valor`. Después quita los renglones que no son de tu unidad de observación y los
faltantes de tu variable numérica. Cada `filter()` va seguido de cuántos
renglones quitó."""),
    ("code", """renglones_inicio <- nrow(serie)

# Agrega dentro de select() las demás columnas que vas a usar
serie <- select(serie, tu_variable, tu_grupo)

# Tipos: por ejemplo, serie <- mutate(serie, tu_grupo = factor(tu_grupo))
"""),
    ("code", """# Faltantes de tu variable numérica
sum(is.na(serie$tu_variable))

serie <- filter(serie, !is.na(tu_variable))
renglones_inicio - nrow(serie)     # renglones quitados
renglones_inicio                   # de cuántos"""),
    ("md", """*Escribe aquí cuántos renglones quitaste en cada paso, de cuántos, y por qué.*"""),

    # 2.2 ------------------------------------------------------------------------
    ("md", """## 2.2 · Distribución"""),
    ("code", """# Tabla de frecuencias de tu variable categórica, con count()
"""),
    ("code", """# Gráfica de barras, ordenada de mayor a menor
"""),
    ("code", """# Mínimo, máximo y rango de tu variable numérica
"""),
    ("code", """# Histograma con dos anchos de intervalo distintos
"""),
    ("md", """*Escribe aquí qué ancho elegiste, por qué, y cómo describes la forma: cuántos
picos tiene y hacia dónde se alarga.*"""),
    ("code", """# Frecuencia acumulada con stat_ecdf()
"""),
    ("md", """*Escribe aquí: "el \\_\\_% de mis observaciones está en \\_\\_ o menos".*"""),

    # 2.3 ------------------------------------------------------------------------
    ("md", """## 2.3 · Posición y atípicos"""),
    ("code", """# Cuartiles y rango intercuartil (RIC)
"""),
    ("md", """*Escribe aquí una oración que interprete Q₁ y Q₃ con las unidades de tu
variable.*"""),
    ("code", """# Un percentil útil para una decisión de tu área
"""),
    ("md", """*Escribe aquí por qué elegiste ese percentil y qué parte de la distribución deja
sin describir.*"""),
    ("code", """# Diagrama de caja y resumen de cinco números
"""),
    ("code", """# Cercas con la fórmula: Q1 - 1.5 * RIC y Q3 + 1.5 * RIC, y cuántas observaciones quedan fuera
"""),
    ("md", """*Escribe aquí qué son las observaciones marcadas y qué decidiste hacer con
ellas.*"""),
    ("code", """# Caja segmentada por tu variable categórica
"""),
    ("md", """*Escribe aquí si la segmentación cambió qué observaciones quedan marcadas.*"""),

    # 2.4 ------------------------------------------------------------------------
    ("md", """## 2.4 · Centro

Desde aquí, `x` es tu variable numérica como vector."""),
    ("code", """x <- serie$tu_variable"""),
    ("code", """# Moda de tu variable categórica y clase modal de tu variable numérica
"""),
    ("code", """# Primero a mano: la media con la fórmula, y después con mean()
"""),
    ("code", """# Mediana
"""),
    ("code", """# Histograma con la media y la mediana marcadas con geom_vline()
"""),
    ("code", """# Porcentaje de observaciones debajo de la media
"""),
    ("md", """*Escribe aquí cuál de las dos, media o mediana, describe mejor tu variable, con
una razón que salga de la forma del histograma, y qué indica el porcentaje debajo
de la media.*"""),

    # 2.5 ------------------------------------------------------------------------
    ("md", """## 2.5 · Peso de cada renglón

*Escribe aquí: "cada renglón de mi base representa a \\_\\_".*

### Parte 1 · La media de las medias"""),
    ("code", """# Con factor de expansión: media = weighted.mean(tu_variable, factor) y n = sum(factor)
por_grupo <- serie |>
  group_by(tu_grupo) |>
  summarize(media = mean(tu_variable), n = n())
por_grupo

mean(por_grupo$media)                         # cada grupo cuenta uno
weighted.mean(por_grupo$media, por_grupo$n)   # cada grupo pesa por su tamaño
mean(serie$tu_variable)                       # todos los renglones"""),
    ("code", """# A mano: la media ponderada de las medias con sum(w * x) / sum(w)
"""),
    ("md", """*Escribe aquí las tres cifras con unidades, cuáles coinciden y por qué, qué
grupos alejan la media simple de las medias de la media general, y qué pregunta
contesta "el promedio de los promedios de cada grupo".*

### Parte 2 · El peso según tu pregunta

*Escribe aquí tu caso (A, B, C o D) y su justificación.*"""),
    ("code", """# Si ponderas: la media ponderada a mano, sum(w * x) / sum(w), y después con weighted.mean()
"""),
    ("code", """# La comprobación de tu caso
"""),
    ("md", """*Escribe aquí cuánto se separan la media simple y la ponderada, por qué en esa
dirección, y el resultado de tu comprobación. Si no ponderas: por qué tu pregunta
no lo necesita y qué columna usarías como peso si tu pregunta fuera otra.*

**Solo caso A y caso B:** la mediana con factor o con población."""),
    ("code", """mediana_con_factor <- function(x, w) {
  o <- order(x)
  x[o][which(cumsum(w[o]) / sum(w) >= 0.5)[1]]
}"""),
    # 2.6 ------------------------------------------------------------------------
    ("md", """## 2.6 · Media geométrica

### Solo si tu base es una serie de tiempo

Si tu serie ya es una tasa, cambia `con_variacion$variacion` por tu columna de
tasa."""),
    ("code", """con_variacion <- filter(serie, !is.na(variacion))
factores <- 1 + con_variacion$variacion / 100
n <- length(factores)                 # número de variaciones"""),
    ("code", """# Primero a mano: la media geométrica con prod(), y después con exp(mean(log()))
"""),
    ("code", """# La media aritmética de tus variaciones
"""),
    ("code", """# Reconstruye tu último valor con cada media: valor_inicial * (1 + tasa / 100)^n
# y compáralo con last(serie$valor)
"""),
    ("md", """*Escribe aquí cuál de las dos medias reproduce tu último valor, y qué deja fuera
tu tasa promedio.*

### Todas las demás bases

*Escribe aquí por qué tus renglones no se encadenan, y qué variable de tu misma
fuente sí lo haría. Si tu variable es una tasa de crecimiento de unidades
distintas, calcula las tres medias en una celda de código y di cuál reproduce el
crecimiento del total.*"""),

    # 2.7 ------------------------------------------------------------------------
    ("md", """## 2.7 · Dispersión"""),
    ("code", """# Primero a mano: la varianza con la fórmula, y después con var()
"""),
    ("code", """# La desviación estándar con sqrt() de la varianza, y después con sd()
"""),
    ("code", """# El coeficiente de variación, solo si tu variable es positiva y su cero significa ausencia
"""),
    ("md", """*Escribe aquí la tabla con el rango, el RIC, la desviación estándar y, si lo
calculaste, el coeficiente de variación, con sus unidades. Si omitiste el
coeficiente, escribe por qué.*"""),
    ("code", """# Una observación menos: usa < max() si tu cola va a la derecha, > min() si va a la izquierda
sin_extremo <- filter(serie, tu_variable < max(tu_variable))
nrow(serie) - nrow(sin_extremo)       # renglones quitados

# Recalcula la desviación estándar y el RIC
"""),
    ("code", """# Por grupo
serie |>
  group_by(tu_grupo) |>
  summarize(n = n(), media = mean(tu_variable), de = sd(tu_variable), ric = IQR(tu_variable))"""),
    ("md", """*Escribe aquí cuál medida cambió más sin la observación más alejada, qué grupo
está más disperso, y cuál medida describe mejor la dispersión de tu variable, con
una razón que salga de su histograma o de su diagrama de caja.*"""),

    # 2.8 ------------------------------------------------------------------------
    ("md", """## 2.8 · Forma

*Escribe aquí el nombre de la forma de tu histograma, y si la media y la mediana
quedan donde esa forma lo anticipa.*"""),
    ("code", """# Primero a mano: el coeficiente de asimetría con la fórmula
d <- x - mean(x)
"""),
    ("code", """asimetria <- function(x) {
  d <- x - mean(x)
  mean(d^3) / mean(d^2)^(3/2)
}

curtosis <- function(x) {
  d <- x - mean(x)
  mean(d^4) / mean(d^2)^2 - 3       # 0 para una normal
}

asimetria(x)
curtosis(x)"""),
    ("code", """# Una observación menos: la asimetría y la curtosis sin el mismo valor de 2.7
asimetria(sin_extremo$tu_variable)
curtosis(sin_extremo$tu_variable)"""),
    ("md", """*Escribe aquí el signo y el tamaño de los dos coeficientes, si coinciden con tu
histograma y cuánto cambiaron sin la observación más alejada.*"""),
    ("code", """# Porcentaje a menos de k desviaciones estándar de la media
for (k in 1:3) {
  print(c(k = k,
          observado = mean(abs(x - mean(x)) <= k * sd(x)) * 100,
          chebyshev = (1 - 1 / k^2) * 100))
}"""),
    ("code", """# El intervalo media ± 2 desviaciones estándar
"""),
    ("md", """*Escribe aquí la tabla contra la regla empírica (68%, 95% y 99.7%) y el mínimo de
Chebyshev, qué indica el intervalo de media ± 2 desviaciones estándar, y cuál de
las dos reglas describe mejor tu variable.*"""),

    # 2.9 y 2.10 -----------------------------------------------------------------
    ("md", """## 2.9 · Límites de tus cifras

*Escribe aquí al menos tres límites de tu base y de tus cifras. Cada límite nombra
una columna, una cifra o un supuesto de tu cuaderno.*"""),
    ("md", """## 2.10 · Uso de inteligencia artificial

Ver [Postura sobre IA](https://cjjmdata.github.io/analisis_datos_i/curso/postura-ia.html).

*Escribe aquí qué herramienta usaste, para qué parte, qué le preguntaste y qué
hiciste con la respuesta. Si le pediste cifras de esta actividad, escribe si usó
un peso, qué media usó para tasas, entre qué dividió la desviación estándar y qué
fórmula de asimetría usó. Si no usaste ninguna, escribe "No usé IA en esta
actividad".*"""),

    ("md", """---

## Cómo entregar

1. Entorno de ejecución → **Reiniciar y ejecutar todo**.
2. Revisa que ninguna celda termine en error y que se vean todas las gráficas.
3. Archivo → Descargar → **Descargar .ipynb**.
4. Sube ese archivo a la actividad en Brightspace."""),
]


def celda(tipo, fuente):
    lineas = fuente.split("\n")
    fuente_ipynb = [l + "\n" for l in lineas[:-1]] + [lineas[-1]]
    if tipo == "md":
        return {"cell_type": "markdown", "metadata": {}, "source": fuente_ipynb}
    return {"cell_type": "code", "execution_count": None, "metadata": {},
            "outputs": [], "source": fuente_ipynb}


def escribe(nombre, celdas):
    nb = {
        "cells": [celda(t, s) for t, s in celdas],
        "metadata": {
            "kernelspec": {"display_name": "R", "language": "R", "name": "ir"},
            "language_info": {"name": "R"},
            "colab": {"provenance": []},
        },
        "nbformat": 4,
        "nbformat_minor": 0,
    }
    destino = RAIZ / "cuadernos" / nombre
    destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{nombre}: {len(celdas)} celdas "
          f"({sum(1 for t, _ in celdas if t == 'code')} de código)")


escribe("a02_ver-y-resumir.ipynb", A02)
