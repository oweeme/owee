# Guía de textos de enseñanza en Owee (0.1)

Modelos para escribir clases, problemas y artículos de **matemáticas, física y programación**. Sirven de plantilla: copia la forma y cambia el contenido. Las palabras salen del léxico aprobado; si falta una, se pide en un lote y mientras tanto se describe con un compuesto.

Reglas generales (de la Gramática): orden SOV, el verbo solo es una orden, `ka` al final de la pregunta, `no` después del verbo, una sola marca de tiempo por texto, un compuesto = un significado.

## 1. Enunciado de un problema

Forma: **datos** → **orden** → **pregunta** (`reda` = resultado, `bema` = cantidad).

```owee
ga fo dapa
reda bema ka
```
*(3 y 4, sumar. ¿Cuánto es el resultado?)*

Con historia: se cuentan los datos y la pregunta cierra.

```owee
me ga kedo pase
tu me fo kedo pema
me bema ka
```
*(Yo tengo 3 unidades. Tú me das 4. ¿Cuántas tengo?)*

## 2. Definición

Forma: **término `se` definición.** Una definición, un término.

```owee
shome se enu duma
```
*(El calor es energía en movimiento.)*

```owee
selo-dase se selo-loka dase
```
*(El diámetro es la distancia del círculo.)*

## 3. Teorema, hipótesis y demostración

Forma del teorema: **`ke` hipótesis, conclusión.** El teorema es `tare-soma`; la hipótesis, `ke-soma`; el axioma, `pado-tare`.

```owee
ke banu-fese du dapa
reda banu-fese se
```
*(Si se suman dos enteros, el resultado es entero.)*

Forma de la demostración (`tare-loke-pema`): pasos numerados con `be`, `du`, `ga`…; `kasu` introduce la razón; `gune` cierra.

```owee
be: banu-fese re banu-fese dapa
du: reda bo banu-fese mude, kasu dapa se banu-fese
gune
```
*(1: se suman dos enteros. 2: el resultado queda dentro de los enteros, porque la suma es completa. Fin.)*

## 4. Solución paso a paso

Un paso = una línea; cada paso empieza con su número; la verificación va al final con `kare-mede`.

```owee
be: ga fo dapa
du: reda mu se
ga: kare-mede, tare
```
*(1: 3 más 4. 2: el resultado es 7. 3: verificación, verdadero.)*

## 5. Leer una fórmula en voz alta

Se lee de izquierda a derecha con las palabras de la tabla de operaciones (Matemáticas 2.0, §11): `dapa`, `dopo`, `kebu`, `faku`, `se`, `pa`, `po`, `raku`.

```owee
ga dapa fo se mu
```
*(3 + 4 = 7.)*

## 6. Experimento (física)

Forma: **dónde** (`lare-dare-kuma`), **qué se mide** (`mede`), **resultado** (`reda`), **incertidumbre** (`mede-sufugo`).

```owee
lare-dare-kuma bo, me sape mede
reda beka
mede-sufugo mora
```
*(En el laboratorio, yo mido la velocidad. Escribe el resultado. La incertidumbre existe.)*

## 7. Código (programación)

El código se escribe tal cual, en su lenguaje. Los **comentarios** y los nombres propios del enunciado van en Owee. Una función se nombra con un verbo; una variable, con un sustantivo.

```owee
funa: dapa
bara: reda
```
*(Función: sumar. Variable: resultado.)*

## 8. Estilo

- Una idea por línea; frases cortas.
- Los números, en dígitos Owee; las fórmulas, en `#…` como en Matemáticas 2.0.
- Una palabra técnica nueva se define la primera vez con la forma **término `se` definición**.
- Las palabras de otras lenguas (nombres de lenguajes, marcas) se escriben por el sonido o se dejan tal cual en el bloque de código.
