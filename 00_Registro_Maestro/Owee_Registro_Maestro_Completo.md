# Owee --- Registro maestro del idioma, escritura y sistema digital

**Estado:** consolidación de todo lo definido desde el inicio del
proyecto. Las secciones 1–80 son el registro histórico (hasta Owee Script / Owee Sans 3.0);
las secciones 81 en adelante registran cada decisión posterior, hasta Owee Script 3.4 y el lote 22.
**La norma vigente resumida** está en la *Especificación normativa 2.0* (`01_Especificacion/`); el
léxico vigente, en `02_Diccionario/datos/*.tsv`.\
**Objetivo:** servir como fuente maestra de referencia para continuar el
idioma, los cuadernos, el diccionario, la fuente, el IME y futuras
implementaciones.

------------------------------------------------------------------------

## 1. Visión general

Owee es un idioma construido orientado a ser práctico, internacional,
fácil de pronunciar, contextualmente expresivo y con una escritura
propia.

Principios del proyecto:

-   no traducir español → Owee palabra por palabra;
-   vocabulario conceptual y composicional;
-   gramática analítica, sin conjugaciones por persona, género o número;
-   pronunciación regular;
-   escritura por bloques silábicos;
-   representación romanizada oficial para aprendizaje y sistemas
    digitales;
-   escritura nativa propia para uso visual;
-   complejidad principalmente visual/compositiva, manteniendo simple la
    lengua hablada;
-   capacidad de funcionar en web, Linux, documentos, aplicaciones y
    posteriormente otras plataformas.

Inspiraciones conceptuales: economía contextual/directa de lenguas como
chino y persa, y claridad fonética comparable a sistemas regulares como
finés o español. Owee no copia ninguna de estas lenguas.

------------------------------------------------------------------------

# PARTE I --- FONOLOGÍA

## 2. Owee Phonology 1.0 --- cerrada

### Vocales

``` text
a e o u
```

La vocal **i no existe en Owee**.

### Alargamiento opcional

``` text
aa ee oo uu
```

### Consonantes

``` text
p b t d k g
f s
m n
l r
sh ch
```

Hay 14 consonantes.

`sh` y `ch` son fonemas individuales.

### R

Owee utiliza una sola `r` suave/corta, comparable a la r simple
española.

No existe `rr`.

### Estructura silábica

Solo:

``` text
V
CV
```

No existen:

-   consonantes finales;
-   grupos consonánticos;
-   letras mudas;
-   tonos gramaticales;
-   vocal `i`.

### Acento

Siempre en la primera sílaba.

### Inventario silábico

14 consonantes × 4 vocales = 56 sílabas CV.

Más 4 vocales aisladas:

``` text
A E O U
```

Total:

**60 sílabas básicas.**

### Matriz canónica

``` text
      A   E   O   U
P     PA  PE  PO  PU
B     BA  BE  BO  BU
T     TA  TE  TO  TU
D     DA  DE  DO  DU
K     KA  KE  KO  KU
G     GA  GE  GO  GU
F     FA  FE  FO  FU
S     SA  SE  SO  SU
M     MA  ME  MO  MU
N     NA  NE  NO  NU
L     LA  LE  LO  LU
R     RA  RE  RO  RU
SH    SHA SHE SHO SHU
CH    CHA CHE CHO CHU
```

------------------------------------------------------------------------

# PARTE II --- GRAMÁTICA

## 3. Filosofía gramatical

Regla general:

> **La estructura comunica lo necesario; el contexto evita repetir lo
> obvio.**

Owee es principalmente analítico.

No hay flexión obligatoria por:

-   persona;
-   género;
-   número;
-   tiempo verbal.

## 4. Orden básico

Orden principal:

``` text
SUJETO + COMPLEMENTOS / OBJETO + ACCIÓN
```

SOV.

Ejemplo:

``` text
me suna nume
```

Análisis:

``` text
me   suna   nume
yo   agua   desear
```

Sentido: «Quiero agua».

## 5. Tiempo

Presente normalmente no marcado.

``` text
pe = anterior / pasado
te = ahora / actual
pu = posterior / futuro
```

Plantilla:

``` text
S + O/C + TIEMPO + V
```

`te` normalmente puede omitirse cuando el presente es evidente.

## 6. Negación

``` text
no
```

Se coloca inmediatamente antes del elemento o acción negados.

Regla general:

``` text
TIEMPO + NEGACIÓN + ACCIÓN
```

## 7. Preguntas

Pregunta sí/no:

``` text
... ka
```

`ka` funciona como partícula interrogativa final.

Interrogativos conceptuales:

``` text
ka-nara = quién
ka-kore = dónde
ka-bema = cuánto/cuántos
ka-kasu = por qué
ka-mode = cómo
ka-tera = cuándo
```

La posición exacta de los interrogativos informativos todavía debe
terminar de normativizarse.

## 8. Pronombres

Confirmados:

``` text
me = yo
tu = tú
ra = él / ella
ne = grupo / plural humano
```

Formas utilizadas y pendientes de auditoría final:

``` text
mene = nosotros
tune = ustedes
rane = ellos/ellas
```

No existe género gramatical obligatorio.

## 9. Artículos

No existen artículos obligatorios equivalentes a:

``` text
el la los las un una
```

## 10. Plural

El plural se interpreta principalmente por contexto.

Se utiliza una marca explícita de grupo solamente cuando sea necesaria.

Regla:

> **No expresar dos veces una información que ya está inequívocamente
> expresada.**

## 11. Modificadores y compuestos

Orden:

``` text
CONCEPTO + MODIFICADOR
```

La misma lógica se aplica a palabras compuestas:

``` text
principal + modificador
```

## 12. Posesión

Orden:

``` text
POSEEDOR + POSEÍDO
```

Ejemplo:

``` text
me kuma
```

= mi casa.

Raíz:

``` text
pase = posesión / pertenencia
```

Ejemplo:

``` text
me kuma pase
```

= tengo una casa / casa pertenece a mí según contexto.

## 13. Identidad, existencia y localización

``` text
gade = identidad
mora = existencia / presencia
```

La localización puede expresarse sin cópula mediante operadores
espaciales.

Ejemplo:

``` text
me kuma bo
```

= estoy en casa.

## 14. Espacio

``` text
bo = interior / en
ba = exterior / fuera
to = hacia
de = desde
go = arriba
gu = abajo
le = cerca
lu = lejos
```

## 15. Lógica y relaciones

``` text
re = y
lo = o
ke = si / condición
ko = con
so = sin
balo = contraste / pero
kasu = causa / razón
mode = manera / método
```

## 16. Cantidad y comparación

``` text
bema = cantidad
pa = más / incremento
po = menos / reducción
se = igualdad / similitud
```

Ejemplos derivados:

``` text
bema-pa = más
bema-po = menos
fure-pa = caliente
fure-po = frío
faro-pa = fuerte
faro-po = débil
gore-pa = grande
gore-po = pequeño
sape-pa = rápido
sape-po = lento
dema-pa = difícil
dema-po = fácil
```

## 17. Modalidad

``` text
pode = posibilidad / capacidad
pelo = responsabilidad / deber
nume = deseo
moke = necesidad
```

Ejemplos:

``` text
daro nume = querer trabajar
daro moke = necesitar trabajar
daro pode = poder trabajar
daro pelo = deber trabajar
```

------------------------------------------------------------------------

# PARTE III --- VOCABULARIO CONCEPTUAL

## 18. Núcleo inicial

``` text
nara = persona
suma = vida
gora = mundo / entorno
kore = lugar
duma = movimiento
dare = hacer / producir
rela = unión / conexión
faro = fuerza (vigor)   [2026-10-12: la energía es `enu`; `faro-enu` = fuerza energética]
salo = luz
suna = agua
gume = materia
sura = aire
fure = temperatura
bema = cantidad
lare = saber / conocer
rena = pensar
sone = sonido
reka = comunicación
luma = percepción
nume = deseo
kuma = hogar
```

## 19. Ontología

``` text
mora = existencia
gade = identidad
kema = objeto
palo = parte
dore = forma
```

## 20. Naturaleza

``` text
taro = tierra
kuna = cielo
pore = fuego
nelo = planta
ruma = animal
sade = sol
mune = luna
```

## 21. Cuerpo y funciones

``` text
bora = cuerpo
maku = mano
tume = cabeza
loke = ojo
sabe = boca
noke = nariz
kalu = pierna
doma = corazón / centro corporal
pume = comer
sule = dormir
```

## 22. Mente

``` text
mena = memoria
karo = entender
dune = sentir / estado interno
soma = idea
paku = atención
```

## 23. Acciones

``` text
kade = usar
pema = dar
gura = recibir
telo = cambiar
bure = abrir
kose = cerrar
delo = tomar
fena = poner
```

## 24. Relaciones humanas

``` text
naro = grupo humano
mela = familia
reme = amistad
daro = trabajo
kume = intercambio
galo = ayuda
```

## 25. Tiempo conceptual

``` text
tera = tiempo
pado = comienzo
gune = fin
dure = duración
kelo = ciclo
```

## 26. Necesidades y hogar

``` text
fame = comida
nobe = bebida
kopa = contenedor
tabe = superficie de apoyo
sede = asiento
bume = ropa
gase = limpieza
dabo = suciedad
moke = necesidad
fadu = seguridad
```

## 27. Cualidades escalares

``` text
gore = tamaño
lafe = calidad / valoración (propuesto; no totalmente congelado)
sape = velocidad
dema = dificultad
kare = corrección
mude = lleno
nuse = vacío
tame = nuevo
gule = viejo
fese = límite / completitud
```

## 28. Colores

``` text
rale = rojo
nede = verde
kulo = azul
kale = amarillo
bore = negro
fale = blanco
```

`kulo` y `kale` quedaron estables (§111).

## 29. Familia

``` text
pade = progenitor
naku = descendiente / hijo
sare = hermano/a
```

`sare` quedó estable (§111).

## 30. Sociedad

``` text
saro = comunidad
bade = autoridad
foma = regla
dese = decisión
pelo = responsabilidad
```

## 31. Aprendizaje e información

``` text
tase = aprender
fela = enseñar
doke = información / datos
sena = signo
beka = escritura
lodu = lectura
```

## 32. Tecnología

``` text
meka = máquina
mado = cálculo / procesamiento
```

## 33. Objetos y acceso

``` text
lobe = cubierta / techo
feke = herramienta
nado = acceso / paso
```

## 34. Estado físico

``` text
pose = posición / postura
tada = contacto
kefe = sostener / soporte
bosa = rotura
rude = reparación
sado = salud
```

## 35. Emociones

``` text
lena = agrado
saku = alerta / miedo
malo = calma
fada = enojo
lore = afecto
```

## 36. Comercio y valor

``` text
bado = valor
mase = recurso
kera = obtener
fedo = pago
```

## 37. Medición

``` text
mede = medir
dase = distancia
```

## 38. Abstractos

``` text
pode = posibilidad
tare = realidad / verdad
```

------------------------------------------------------------------------

# PARTE IV --- MATEMÁTICAS

## 39. Nombres oficiales de los dígitos

``` text
0 = cho
1 = be
2 = du
3 = ga
4 = fo
5 = sa
6 = ku
7 = mu
8 = na
9 = she
```

## 40. Escalas

``` text
10        = tanu
100       = gabu
1 000     = soku
1 000 000 = benu
```

## 41. Operaciones

``` text
dapa = suma
dopo = resta
kebu = multiplicación
faku = división
se   = igualdad
pa   = mayor / más
po   = menor / menos
doto = separador decimal
palo = parte / fracción
```

La antigua propuesta `por` para porcentaje no está establecida y no debe
adoptarse silenciosamente.

------------------------------------------------------------------------

# PARTE V --- OWEE SCRIPT

## 42. Principio de escritura

Owee utiliza una escritura propia.

Regla fundamental:

> **1 sílaba = 1 bloque visual.**

Dirección:

``` text
izquierda → derecha
```

Una palabra es una secuencia de bloques silábicos.

La escritura romanizada sigue siendo oficial como modo de:

-   aprendizaje;
-   entrada de teclado;
-   intercambio digital;
-   depuración;
-   compatibilidad.

## 43. Estética y construcción

Objetivos:

-   escritura propia, no mezcla de alfabetos existentes;
-   apariencia geométrica + orgánica;
-   apta para escritura manual;
-   deducible, no colección arbitraria de símbolos;
-   formas impresas y manuscritas reconocibles;
-   preferiblemente 1--3 trazos por bloque;
-   evitar puntos minúsculos obligatorios;
-   construcción conceptual sobre celda aproximada;
-   esqueleto consonántico central;
-   extensión vocálica integrada.

## 44. Regla direccional de vocales

``` text
       A
       ↑
E ← [C] → O
       ↓
       U
```

Por tanto:

``` text
A = extensión superior
E = extensión izquierda
O = extensión derecha
U = extensión inferior
```

No se trata de dibujar una flecha literal; la dirección se integra en el
diseño.

Vocales largas pueden representarse mediante una extensión
reconociblemente prolongada o duplicada.

Las vocales aisladas utilizan un portador neutro más la misma regla
direccional.

## 45. Familias consonánticas

Siete familias:

``` text
P/B   = curva lateral
T/D   = arco superior
K/G   = ángulo
F/S   = diagonal curva
M/N   = curva inferior / recipiente
L/R   = curva ascendente
SH/CH = doble curva
```

Transformaciones de pareja:

### Cierre

``` text
P/B
T/D
K/G
M/N
```

### Cruce

``` text
F/S
L/R
SH/CH
```

No se debe usar rotación o espejo como única diferencia entre
consonantes.

## 46. Ejemplos de segmentación

``` text
NARA = NA + RA
SUNA = SU + NA
NUME = NU + ME
```

Frase:

``` text
me suna nume
```

Bloques:

``` text
ME | SU NA | NU ME
```

Compuesto:

``` text
luma-salo
LU-MA + SA-LO
```

## 47. Niveles de escritura previstos

``` text
Nivel 1: romanización
Nivel 2: bloques normales
Nivel 3: escritura avanzada fusionada / fluida
```

El nivel avanzado queda para una fase posterior y nunca debe destruir la
lectura fonética básica.

------------------------------------------------------------------------

# PARTE VI --- ESTÁNDAR DIGITAL

## 48. Romanización como representación digital oficial

Owee Roman no es solamente una transliteración para principiantes.

Es la **representación fonológica digital canónica**.

Arquitectura:

``` text
OWEE ROMAN
    ↓
normalización
    ↓
parser fonológico
    ↓
segmentación V / CV
    ↓
IDs OWEE_SYL_*
    ↓
codificación
    ↓
fuente
    ↓
OWEE SCRIPT
```

Ejemplo:

``` text
me suna nume
↓
me | su-na | nu-me
↓
ME | SU NA | NU ME
↓
[ME] [SU][NA] [NU][ME]
```

## 49. Tres niveles de representación

``` text
Nivel 1: Roman Owee
nara

Nivel 2: representación interna
NA + RA

Nivel 3: Owee Script
[NA][RA]
```

## 50. IDs y Unicode

Los IDs de las sílabas deben ser estables e independientes de:

-   forma del glifo;
-   fuente;
-   punto Unicode provisional.

Primera implementación:

**Unicode Private Use Area (PUA).**

Orden congelado:

``` text
U+E000 A
U+E001 E
U+E002 O
U+E003 U
U+E004 PA
U+E005 PE
...
U+E03B CHU
```

Orden completo:

``` text
A E O U |
PA PE PO PU |
BA BE BO BU |
TA TE TO TU |
DA DE DO DU |
KA KE KO KU |
GA GE GO GU |
FA FE FO FU |
SA SE SO SU |
MA ME MO MU |
NA NE NO NU |
LA LE LO LU |
RA RE RO RU |
SHA SHE SHO SHU |
CHA CHE CHO CHU
```

Los rangos:

``` text
U+E000 – U+E03B = 60 sílabas
U+E03C – U+E03F = reservados
U+E040 – U+E049 = dígitos Owee 0–9
```

Una futura propuesta Unicode puede migrar la codificación sin redefinir
el idioma.

------------------------------------------------------------------------

# PARTE VII --- FUENTES

## 51. Owee Sans 1

Primera fuente funcional.

Formatos producidos:

``` text
TTF
OTF
WOFF2
```

Logró demostrar:

``` text
PUA → fuente → glifo Owee
```

Problema observado en uso real:

-   glifos visualmente pequeños;
-   detalles demasiado finos;
-   lectura difícil a tamaños normales;
-   demasiado espacio alrededor de algunos símbolos.

Aun así, sus glifos constituyen la referencia canónica visual sobre la
que se decidió continuar.

## 52. Owee Sans 2

Fue una exploración de estética:

-   más geométrica;
-   modular;
-   tecnológica.

También añadió una propuesta digital para números.

Sin embargo, la prueba real mostró dos problemas:

1.  cambió demasiado las formas establecidas en los documentos
    educativos;
2.  el generador TTF no conservó correctamente algunos trazos y produjo
    segmentos/cuadrados incorrectos.

Decisión:

**Owee Sans 2 no se considera estándar.**

Sirve como experimento de diseño.

## 53. Owee Sans 3

Objetivo:

-   volver a los glifos canónicos de Owee Sans 1;
-   hacerlos claramente legibles;
-   aumentar el tamaño visual;
-   reducir espacio horizontal;
-   mantener frases compactas;
-   integrar los números oficiales;
-   conservar los mismos PUA de las 60 sílabas.

Criterios de diseño:

``` text
EM:              1000
altura visible:  mayor que Sans 1
advance width:   aproximadamente 650
margen lateral:  reducido
lectura objetivo: 16–20 pt
```

Una frase Owee no debe ocupar innecesariamente mucho más ancho que una
frase romanizada.

Como cada glifo Owee representa una sílaba completa, la escritura tiene
potencial para ser bastante compacta.

## 54. Regla de consistencia tipográfica

Los materiales educativos son una referencia normativa.

La fuente digital debe reproducir el mismo sistema visual.

No se debe:

-   redefinir silenciosamente un glifo;
-   cambiar su valor fonológico;
-   crear otra forma incompatible solamente por estética.

Sí se puede mejorar:

-   grosor;
-   curvas;
-   hinting;
-   proporción;
-   espaciado;
-   tamaño visible;
-   legibilidad.

------------------------------------------------------------------------

# PARTE VIII --- NÚMEROS EN OWEE SCRIPT

## 55. Representación

La pronunciación y el glifo numérico son conceptos relacionados pero
distintos.

Ejemplo:

``` text
2
```

se pronuncia:

``` text
du
```

pero al escribir con teclado Owee, la tecla `2` debe insertar
directamente el glifo numérico Owee para 2.

No es necesario escribir `du`.

## 56. PUA numérico

``` text
0 → U+E040 → cho
1 → U+E041 → be
2 → U+E042 → du
3 → U+E043 → ga
4 → U+E044 → fo
5 → U+E045 → sa
6 → U+E046 → ku
7 → U+E047 → mu
8 → U+E048 → na
9 → U+E049 → she
```

Las formas deben corresponder con los símbolos establecidos en los
materiales de matemáticas Owee, no con una reinterpretación arbitraria.

------------------------------------------------------------------------

# PARTE IX --- IME OWEE / FCITX5

## 57. Motivo del IME

Instalar Owee Sans por sí solo no convierte texto romano.

Una aplicación como OnlyOffice recibe:

``` text
suna
```

como caracteres latinos normales.

La fuente Owee contiene los caracteres PUA, por lo que es necesario:

``` text
teclado romano
→ parser Owee
→ PUA
→ Owee Sans
```

El IME realiza esta conversión.

Se descartó usar ligaduras OpenType para transformar secuencias latinas
automáticamente, porque mezclaría:

-   representación;
-   búsqueda;
-   copia;
-   edición;
-   semántica del texto.

## 58. Comportamiento del IME

Ejemplo:

El usuario escribe:

``` text
suna
```

El preedit puede mostrar:

``` text
suna
```

Al pulsar espacio:

``` text
SU + NA
```

se convierten en los caracteres PUA correspondientes.

Comportamientos definidos:

-   Space confirma palabra;
-   Enter confirma palabra y permite Enter;
-   Backspace edita preedit;
-   Escape cancela;
-   puntuación confirma palabra y continúa;
-   palabra Owee inválida puede conservarse en romano para evitar
    pérdida de datos;
-   `sh` y `ch` se detectan antes que consonantes simples;
-   `i` es inválida;
-   Ctrl/Alt/Super deben pasar atajos al sistema.

## 59. Desarrollo en Deepin 25.2

Entorno comprobado:

``` text
Fcitx5 5.1.12
GCC/G++ 12.3
CMake 3.31.4
```

El primer código falló porque `fcitx::Instance` no estaba declarado por
los includes usados.

Corrección:

``` cpp
#include <fcitx/instance.h>
#include <fcitx/inputcontextmanager.h>
```

Después:

``` text
[100%] Built target owee
```

confirmó la compilación correcta.

## 60. Sistema `/usr` de solo lectura

La instalación de sistema intentó copiar:

``` text
/usr/lib/x86_64-linux-gnu/fcitx5/owee.so
```

Deepin respondió:

``` text
Read-only file system
```

Por tanto se adoptó instalación por usuario:

``` text
~/.local/lib/fcitx5/owee.so
~/.local/share/fcitx5/addon/owee.conf
~/.local/share/fcitx5/inputmethod/owee.conf
```

Finalmente Deepin mostró **Owee** dentro de:

``` text
Bluetooth and Devices
→ Keyboard
→ Input Methods
```

Esto confirmó que el IME fue descubierto y agregado correctamente.

## 61. Validación real

Se logró escribir caracteres Owee desde Fcitx5 en OnlyOffice usando Owee
Sans.

Por tanto quedó demostrada la cadena:

``` text
teclado
→ Fcitx5 Owee
→ parser
→ PUA
→ Owee Sans
→ OnlyOffice
```

------------------------------------------------------------------------

# PARTE X --- VERSIONADO Y ARTEFACTOS

## 62. Documentos creados durante el proyecto

Entre los documentos producidos se encuentran:

``` text
Owee_0.1_resumen_grafico.pdf
Owee_Base_1.0_Guia_Estudio_Practica.pdf
Owee_1.0_Cuaderno_Prueba_Conversacional.pdf
Owee_1.0_Tutorial_Completo_Familias.pdf
Owee_Caligrafia_Escolar_Visual_0.2.pdf
Owee_Matematicas_1.0_Cuaderno_Escolar.pdf
Owee_Matematicas_1.0_Completo.pdf
Owee_1.0_Cuaderno_Intermedio_Completo_6_a_12.pdf
Owee_1.0_Cuaderno_Infantil_5_a_10.pdf
Owee_1.0_Curso_Practico_Adultos.pdf
Owee_1.0_Primer_Diccionario_Conceptual.pdf
Owee_Base_1.0_Especificacion_Normativa_Digital.pdf
Owee_Escritura_y_Glifos_Especificacion_3.0.pdf
```

## 63. Fuentes y glifos creados

``` text
Owee_Script_1.0_Glyph_Master.zip
OweeSans_1.0_Font_Package.zip
Owee Script 2.0 experimental
Owee Sans 3.0
```

## 64. IME

``` text
fcitx5-owee-1.0
fcitx5-owee-1.0.1
fcitx5-owee-1.1-digits
```

------------------------------------------------------------------------

# PARTE XI --- DECISIONES PENDIENTES

## 65. Elementos todavía no completamente congelados

Deben revisarse antes de declarar una especificación lingüística
posterior totalmente cerrada:

-   forma final de `mene`, `tune`, `rane`;
-   posición normativa definitiva de interrogativos informativos;
-   `lafe` como raíz de calidad/valoración;
-   prueba auditiva de `kulo` y `kale`;
-   `sare` como término definitivo para hermano/a;
-   porcentaje: no adoptar `por` sin decisión explícita;
-   reglas definitivas de vocales largas en escritura;
-   escritura avanzada fusionada/fluidificada;
-   signos matemáticos propios más allá de los dígitos;
-   eventual puntuación específicamente Owee;
-   futura migración desde PUA si se busca estandarización Unicode.

## 66. Colisiones y decisiones históricas a recordar

``` text
paku = atención
pore = fuego
gune = fin
kalu = pierna
suma = vida
nara = persona
bure = abrir
```

Formas rechazadas o evitadas:

-   `sume` como azul, por proximidad/conflicto;
-   `nare` como atención;
-   reutilizar `bure` para miedo;
-   introducir la vocal `i`.

------------------------------------------------------------------------

# PARTE XII --- REGLAS PARA CONTINUAR EL PROYECTO

## 67. Regla de compatibilidad

No cambiar una decisión lingüística estable solamente para resolver un
problema de software o tipografía.

Separar siempre:

``` text
IDIOMA
↓
FONOLOGÍA / GRAMÁTICA / VOCABULARIO

ESCRITURA
↓
BLOQUES / GLIFOS

CODIFICACIÓN
↓
IDs / PUA / Unicode

TIPOGRAFÍA
↓
TTF / OTF / WOFF2

ENTRADA
↓
IME / parser / teclado
```

Cada capa puede evolucionar sin redefinir innecesariamente las
anteriores.

## 68. Regla para nuevas fuentes

Antes de declarar estable una nueva versión:

-   probar 12 pt;
-   probar 16 pt;
-   probar 20 pt;
-   probar 26 pt;
-   probar texto continuo;
-   probar números;
-   probar OnlyOffice/LibreOffice;
-   probar navegador;
-   comprobar ancho de oración;
-   comprobar diferencias entre glifos similares;
-   comprobar lectura para usuarios con dificultades visuales.

## 69. Regla de referencia visual

Los cuadernos y especificaciones aprobadas deben permanecer
sincronizados con la fuente.

Si una fuente cambia solamente por legibilidad:

``` text
valor fonológico = igual
ID = igual
PUA = igual
forma reconocible = igual
```

Solo deben variar detalles tipográficos.

------------------------------------------------------------------------

# PARTE XIII --- ESTADO ACTUAL CONSOLIDADO

## 70. Lo que ya funciona

``` text
Fonología Owee 1.0            ✓
60 sílabas básicas            ✓
gramática base                ✓
vocabulario conceptual amplio ✓
sistema numérico              ✓
escritura silábica            ✓
romanización oficial          ✓
PUA provisional               ✓
fuente TTF/OTF/WOFF2          ✓
web                           ✓
Fcitx5 IME                    ✓
Deepin                        ✓
OnlyOffice                    ✓
entrada real de Owee          ✓
```

## 71. Trabajo actual

La prioridad actual es:

**Owee Sans 3 y refinamiento de legibilidad.**

Objetivos inmediatos:

1.  mantener los glifos educativos ya establecidos;
2.  hacerlos mucho más claros;
3.  reducir espacio horizontal;
4.  integrar correctamente los diez números;
5.  probar texto real a tamaños normales;
6.  actualizar el IME con números;
7.  mantener coherencia entre documentación, fuente e implementación.

------------------------------------------------------------------------

# PARTE XIV --- PRINCIPIOS FUNDAMENTALES RESUMIDOS

``` text
OWEE
│
├── 4 vocales: a e o u
├── 14 consonantes
├── 60 sílabas básicas
├── V / CV
├── acento inicial
├── sin i
├── sin género gramatical
├── sin conjugaciones personales
├── SOV
├── contexto antes que redundancia
│
├── escritura:
│   ├── izquierda → derecha
│   ├── 1 sílaba = 1 bloque
│   ├── consonante = esqueleto
│   └── vocal = dirección
│
├── digital:
│   ├── Roman Owee
│   ├── parser
│   ├── IDs estables
│   ├── PUA
│   ├── Owee Sans
│   └── Fcitx5 IME
│
└── objetivo:
    ├── simple al hablar
    ├── compacto al escribir
    ├── legible
    ├── tecnológicamente usable
    └── independiente de una plataforma
```

------------------------------------------------------------------------

## 72. Regla maestra del proyecto

> **Owee debe poder evolucionar técnicamente sin perder su identidad
> lingüística.**

La fonología define lo que se dice.\
La gramática define cómo se organiza.\
Los conceptos definen lo que significa.\
Owee Script define cómo se representa visualmente.\
Los IDs y PUA permiten almacenarlo.\
Owee Sans permite verlo.\
El IME permite escribirlo.

Estas capas deben mantenerse separadas y compatibles.

------------------------------------------------------------------------

## 73. Principio de univocidad (decidido el 2026-10-12)

> **Una forma = un significado.** Una raíz **no se reutiliza** como palabra para otra idea, y ninguna raíz debe cargar dos significados muy distintos.

Si hace falta una idea nueva, se **extiende con guion** a partir de la raíz (`sade-kelo`, «año»). En el alfabeto romano latino el guion lo muestra; en Owee Script lo muestra el nexo de compuesto (§74).

Cada propuesta nueva se comprueba con `02_Diccionario/datos/verificar_propuestas.py` contra todo el léxico (colisiones exactas, vecinos acústicos, formas distintas con el mismo significado).

## 74. Marcas de escritura en Owee Script

| Código | Glifo | Romano | Función |
|---|---|---|---|
| U+E03C | nexo de compuesto (barra baja) | `-` | une los elementos de un compuesto: `sade-kelo` |
| U+E03D | marca de nombre propio (dos puntos) | inicial mayúscula | precede a un nombre propio: `Ana` |

Disponibles en Owee Sans y Owee School 3.3, en `owee.js`/`owee.ts` y en el IME Fcitx5 1.2. Quedan reservados U+E03E y U+E03F.

## 75. Convención de mayúsculas

En romano Owee **solo los nombres propios** llevan mayúscula inicial; no hay mayúscula de inicio de oración. Esto permite distinguir `Kale` (nombre) de `kale` («amarillo»).

## 76. Pronunciación

Cada letra se pronuncia siempre igual, la sílaba es V o CV y el acento va en la primera sílaba de cada palabra (en un compuesto, de cada elemento). Ver la *Guía de pronunciación* (`03_Material_Ensenanza/Pronunciacion/`).

------------------------------------------------------------------------

## 77. Decisiones del 2026-10-12 (confirmadas por el autor)

| Tema | Decisión |
|---|---|
| Fuerza y energía | `faro` = fuerza (vigor); `enu` = energía; `faro-enu` = fuerza energética |
| Cortesía | «por favor» se expresa con `pode ka` («¿puedes…?»); se descartó `ko lena` |
| Relativas | `NOMBRE, [oración con ra], …`: `ra` hace de «que / quien» y toma el papel del nombre en la subordinada (Gramática 1.1 §9) |
| Negativos | el **signo** negativo es `po` (positivo `pa`); la **resta** es `dopo`; la **negación lógica** es `no` |
| Ordinales | número + `pose`: `be-pose`, `du-pose`, `ga-pose`… |
| Nombres propios | inicial mayúscula en romano y glifo U+E03D en Owee Script |
| Comas | **Relativa**: nombre + coma + oración con `ra`. **Vocativo**: nombre + coma + imperativo, pregunta u oración con `tu` (nunca `ra`). **Repetición**: misma palabra repetida. Ninguna se confunde con otra |
| Canto | el acento sigue en la primera sílaba; en el canto se realiza por duración y altura (romance) o por intensidad (marcha); ver Literatura §8.8 |

------------------------------------------------------------------------

## 78. Niveles de estado de las palabras nuevas

| Estado | Significado |
|---|---|
| ESTABLE / AUDITADO 2.0 | ya forma parte del idioma |
| APROBADA | confirmada por el autor (lista `02_Diccionario/datos/aprobadas.txt`) |
| VERIFICADA | pasó la verificación automática y espera aprobación |
| REVISAR | falló una comprobación (se indica el motivo) |
| PROPUESTA | sin verificar |

La verificación (en `generar_ciencias.py`) comprueba: fonología V/CV sin `i`, que cada parte exista, máximo 3 elementos, forma única y significado único. Para aprobar una forma, añádela a `aprobadas.txt`.

## 79. Informática

Dominio nuevo con **58 términos y una sola raíz nueva**, `bomo` («bug», mezcla recortada de **bo**sa + **m**ado, 2 sílabas, sin vecinos acústicos); el resto son compuestos (`meka-mado` computadora, `mado-foma` programa, `doke-kopa` archivo, `gora-rela` internet, `sena-fadu` contraseña…). Ver la guía *Owee Informática* y la tabla de recomendaciones para desarrolladores.

------------------------------------------------------------------------

## 80. Alargamiento expresivo de vocales (decidido el 2026-10-12)

Las vocales largas (`aa ee oo uu`) ya eran opcionales. Se extienden: la **última vocal puede repetirse** (`tareee` = «¡síííí!») para dar énfasis o prolongar una nota al cantar. No crea palabras ni cambia el significado ni el acento. En Owee Script se repite el bloque de la vocal.

------------------------------------------------------------------------

## 81. Integración con oweelinux y sitios web

El idioma se integra por tres vías, todas generadas desde `08_Integracion/datos/ui_glosario.tsv` y el léxico: **paquetes `.deb`** (fuentes, teclado Fcitx5 1.2, locale `qow_BO`), **traducciones** (gettext `qow.po` / `qow@owee.po` y Qt `.ts` con `ts_rellenar.py`) y un **módulo web** (`owee-i18n.js`: Español / Owee / Owee Script). Regla: **se guarda siempre el romano; el Owee Script solo se pinta al mostrar**. Código de idioma de uso privado: `qow`. Ver `08_Integracion/README.md`.

------------------------------------------------------------------------

## 82. Lote 1 y curso por niveles (2026-10-12)

**Lote 1:** 60 términos de cuerpo, animales, naturaleza concreta y posturas, **sin raíces nuevas** (por ejemplo `bora-lobe` piel, `suma-suna` sangre, `sabe-faro` diente, `taro-goda` piedra, `nelo-maku` hoja, `kalu-kefe` estar de pie); con ellos la cobertura de la lista Swadesh-100 pasa del 56 % al 91 %. **Curso:** 4 niveles (0 Ver y oír, 1 Primeras frases A1, 2 Conversar A2, 3 Leer y crear B1) en `03_Material_Ensenanza/Curso/`, con glifos, romano, pronunciación, traducción, ejercicios y lecturas. Todo texto Owee del curso pasa el validador.

------------------------------------------------------------------------

## 83. Reconciliación con el Primer Diccionario y revisión semántica (2026-10-12)

**Regla confirmada:** una forma nueva no puede existir ya en ningún otro lugar del proyecto, ninguna otra forma puede tener su significado, y las raíces que la componen deben tener un significado adecuado a su creación.

- Se incorporaron al léxico los **29 compuestos del *Primer Diccionario Conceptual 1.0*** que no estaban en los datos (`luma-salo` ver, `luma-sone` oír, `reka-sone` hablar, `duma-bo` entrar, `duma-ba` salir, `gora-rela` internet, `nara-daro` trabajador, `dune-lena` alegría, `bado-bema` precio, `mede-tera`…). **Sus formas mandan:** se retiraron los duplicados propios (`loke-luma`, `sone-luma`, `rela-gora`, `suna-kopa`, `doma-salo`…); `nado-bure`/`nado-kose` conservan su sentido («acceso abierto/cerrado») y sirven también para iniciar y cerrar sesión.
- **Sentidos con el patrón percepción + estímulo:** `luma-salo` (ver), `luma-sone` (oír), `luma-sura` (oler), `luma-fame` (saborear), `luma-tada` (tocar).
- **Aprobados 84 términos** tras la revisión (`02_Diccionario/datos/revision_semantica.md`); ajustados 15 por significado de raíces o confusión acústica (p. ej. `go-pose` ≈ `ga-pose`).
- **Lote 2** (92 términos de vida diaria) verificado y en espera de aprobación. `loda` es «rotación» y el día es `loda-kelo`: hoy, ayer y mañana son `te-/pe-/pu-loda-kelo`.

------------------------------------------------------------------------

## 84. Practicidad, lote 2 aprobado y norma de animales (2026-10-12)

**Criterio de practicidad:** una palabra nueva debe ser **fácil de decir y de recordar**: como máximo **3 elementos y 6 sílabas** (la mayoría de las formas, 334 de 757, tienen 4). La verificación automática lo comprueba. Para simplificar: el almuerzo es `fame-gore-pa`, la cena `gune-fame` (como `pado-fame`, desayuno) y caro/barato son `bado-pa` / `bado-po`.

**Aprobados:** el lote 2 completo (92 términos) y `lu-meka` (nube informática). **Una forma = un significado:** se corrigió además `dune-fada` («enojo sentido») para que no duplique a `fada` («enojo»).

**Animales:** no se crea una palabra por especie; se usa **categoría + rasgo** (`ruma-taro`, `ruma-daro`, `ruma-fame`, `ruma-lore`…). Se retiró `ruma-galo`. **Izquierda/derecha:** `doma-kado` / `doma-kado-no`. En espera de confirmación.

------------------------------------------------------------------------

## 85. Aprobaciones del 2026-10-13, escritorio y traductor

**Aprobados:** `ruma-taro`, `ruma-daro`, `ruma-fame`, `duma-kuma` y la pareja de orientación, que cambió a `doma-kado` (izquierda, «el lado del corazón») y `doma-kado-no` (derecha): `doma-le`/`doma-lu` se descartaron porque, hablados, **suenan igual que la frase «corazón cerca/lejos»** (principio de una forma = un significado). Se corrigió además la lección 1.3 del curso para que su frase no coincida con el compuesto `suna-nuse` («seco»).

**Escritorio:** nombres genéricos de programas y ajustes (`salo-sena-mado` editor de imágenes, `gora-rela-duma` navegador web…) y guía por capas para localizar programas (`08_Integracion/escritorio/README.md`). Los **nombres de marca** (GIMP, Firefox, VS Code…) **no se traducen**; se les añade el nombre genérico en Owee. **Traductor asistido** Owee ⇄ español (prototipo) en la página «Traductor».

------------------------------------------------------------------------

## 86. Revisión del escritorio e inglés por pivote (2026-10-13)

**Escritorio:** al revisar choques acústicos y matices se cambiaron 10 nombres: se evitó el patrón `X-ado-feke` (`nado-`, `mado-`, `sado-`, `bado-feke` sonaban casi igual) y `beka-feke` (que también sería «bolígrafo»). Quedan, por ejemplo, `lodu-beka` (editor de texto), `foma-lodu-beka` (editor de código), `doke-kopa-mado` (gestor de archivos), `salo-sena-mado` (editor de imágenes), `banu-mata` (hoja de cálculo), `banu-meka` (calculadora), `pose-feke` (ratón), `meka-paku` (monitor del sistema); «dispositivos» usa `meka-gume` (hardware). Los 15 se aprobaron.

**Inglés:** cada forma tiene glosa en inglés **por pivote** (su significado en español → `diccionario_es_en.tsv` → `ingles.tsv`); toda forma nueva necesita su entrada (lo exige `verificar_todo.py`). Con ello el **traductor** ofrece Owee ⇄ español e Owee ⇄ inglés.

------------------------------------------------------------------------

**Fin del registro maestro consolidado.**

## 87. Lote 3 — Ciencia y sociedad (95 términos, aprobado)

Biología, Tierra y clima, Educación, Derecho y política, Economía, Lengua, Artes y música, Cultura. Revisión por raíces: cada compuesto usa raíces existentes con significado adecuado, forma y significado únicos, máx. 3 elementos. Correcciones de la revisión: `alumno`=`tase-nara` y `juez`=`foma-nara` (el sufijo `po` significa «menos», no «persona»); `ciudadano`=`saro-nara`; eliminado «tiempo atmosférico» (casi sinónimo de `clima`); ~30 formas renombradas para evitar confusiones al oído (p. ej. terremoto `taro-faro-duma`, libro `beka-seta`, ciencia `lare-seta`).

## 88. Lotes 4 y 5 — Vocabulario de interfaz de oweelinux/KDE (62 términos, aprobados)

Surgen de las capturas de oweelinux (cadenas sin traducir) y de las cadenas más frecuentes de los catálogos KDE/Deepin (`prioridad_cadenas.tsv`). Lote 4: `dore-salo` (apariencia), `dore-seta` (tema), `salo-pa`/`salo-po` (claro/oscuro), `bore-fale` (gris), `meka-tabe-seta` (escritorios), `luma-tada-tabe` (touchpad), `sape-nado` (atajo), `fadu-kose` (bloquear), `nara-pase` (personal), `nara-meka-rela` (interfaz), `loke-tabe-kera` (captura), `mado-foma-kume` (tienda de apps), `gade-no` (otro). Lote 5 (48): opciones, comentario, éxito, ruta, título, fuente, estado, icono, filtro, licencia, imprimir, comando, fecha, color, tipo, etc.

Reglas aplicadas: un solo significado por forma (se descartaron `tera-no` y `nume-reka`, que ya existían; «dispositivo» sigue siendo `meka-gume`); fechas sin palabras nuevas (`loda-kelo` + número para los días, `mune-kelo` + número para los meses); el glosario `ui_glosario.tsv` (190 textos, una fila por texto en inglés, sin repetir) es la única fuente de las traducciones de interfaz y de él se generan `qow.po`, `qow@owee.po` y los JSON web.

## 89. Lote 6 — Alimentos (23 términos, aprobado) y calculadora web

**Raíces nuevas (8), justificadas por frecuencia cotidiana y cultural:** `tabu` (pan), `sebu` (arroz), `fuko` (papa), `mugo` (maíz), y cuatro nombres de la cocina boliviana adaptados a la fonología de Owee, sin `i` ni grupos de consonantes: `kenua` (quinua), `salotena` (salteña), `kunape` (cuñapé), `charake` (charque) *(sustituidos en el lote 19, §104: `kupu`, `tabu-bora-gume`, `dusho`, `bora-gume-sade`)*. **Compuestos (15):** `tabu-gume` harina, `nede-fame` verdura, `ruma-kuna-gume` pollo, `ruma-suna-gume` pescado, `naku-nobe-gume` queso, `lena-gume` azúcar, `nelo-mase` aceite, `suna-fame` sopa, `nelo-nobe` jugo, `fuko-suna-nuse` chuño (papa sin agua), `mugo-nobe` bebida de maíz (api, chicha), `pore-nelo` ají, `pore-sabe` picante, `kale-nelo-fame` plátano, `saro-fame` comida típica. Se reutilizan los ya existentes: `fame` comida, `nelo-fame` fruta, `bora-gume` carne, `naku-nobe` leche, `pado-kopa` huevo, `chaga-rela` sal.

**Calculadora de números** (`calculadora.html`, `07_Sitio_Web/calculadora.js`): teclado con cifras Owee, lectura en voz alta (coeficiente + escala, `doto` decimal, `po` negativo), convertidor número normal ⇄ cifras Owee ⇄ lectura Owee (sin números romanos). Probada con `verificar_todo.py` (lecturas, ida y vuelta 0–3000, evaluador sin `eval`).

## 90. Teclado Keyman de Owee y ajustes de la calculadora

Teclado Keyman (`05_Teclado_IME/keyman-owee`): romano → Owee Script sílaba a sílaba (consonante + vocal → glifo, `sh`/`ch`, guion → nexo de compuesto, mayúscula → marca de nombre, 0–9 → cifras Owee, AltGr + cifra → cifra normal), con teclado táctil para Android/iOS. Se genera con `generar_keyman.py` desde el mismo mapa de glifos que el IME de Fcitx5; el paquete `Owee.kmp` está en `dist/` y en la página *Teclado* del sitio, que incluye una caja de prueba con KeymanWeb. La calculadora ya no usa números romanos: convierte entre cifras Owee, números normales y lectura Owee.

## 91. Lote 7, decisiones aceptadas, sitio público e instalación en el equipo

**Lote 7 (31 términos aprobados)**, vida diaria y verbos de interfaz: `reme-nara` amigo, `pade-pade-pade` bisabuelo/a, `mela-nara` pariente, `kuma-nado` puerta, `kema-tabe` mesa, `kuma-gore-pa` edificio, `kuma-duma-kore` calle, `gase-gume` jabón, `kuma-kema` mueble, `bume-fena` vestirse, `sado-no` enfermo, `sado-meka` ambulancia, `sado-feke-kuma` farmacia, `sape-moke` emergencia, `sado-dare` sanar, `naro-meka` autobús, `taro-meka-raga` tren, `kalu-meka` bicicleta, y los verbos `delo-duma` arrastrar, `delo-gune` soltar, `tada-kade` pulsar, `loke-duma` desplazar, `doke-duma-bo` importar, `doke-duma-ba` exportar, `tare-dare` confirmar, `saro-pema` compartir, `rela-bosa` desconectar, `sena-nara-telo` renombrar, `loke-pema` mostrar, `loke-kose` ocultar. Se descartaron los que ya existían (`sare-naku`, `naku-naku`, `salo-feke`, `maku-bume`, `sura-meka-kuma`, `sade-kelo-palo`, viaje, boleto, frontera). Calendario: días y meses con `loda-kelo` / `mune-kelo` + ordinal.

**Decisiones de Gramática 1.1 y pronombres:** aceptadas las opciones recomendadas (ver «Estado y pendientes», §3.1).

**Sitio público:** `OWEE_PUBLICO=1 python3 07_Sitio_Web/build_site.py` genera el sitio sin la sección *Proyecto* (registro maestro, estado, auditoría, plan, integración, revisión) y sin sus enlaces; `.github/workflows/pages.yml` lo publica en GitHub Pages.

**Instalación en el equipo (Deepin):** `08_Integracion/instalar_en_host.sh` (modo usuario, sin sudo, o `--sistema`) y `probar_host.sh` (comprueba cada pieza). `herramientas/gettext_rellenar.py` crea catálogos de interfaz en Owee para los programas ya instalados a partir del glosario (130 catálogos, 2 135 textos de 82 433; el resto se ve en español).

## 92. Audio de pronunciación (voz sintética)

`03_Material_Ensenanza/Pronunciacion/audio/`: 1 164 archivos `.ogg` (60 sílabas, cifras, las 973 palabras del léxico y las frases del curso y de «frase del día»), generados con `herramientas/sintetizar_audio.py` y la voz Piper `es_MX-ald-medium` (dominio público). Reciben los fonemas de Owee (sh = ʃ, ch = tʃ, r = ɾ, acento en la primera sílaba de cada elemento). Es una **aproximación hecha por una voz de español**, no una grabación nativa; no la he escuchado, solo he comprobado que los archivos existen, no están vacíos y duran lo esperado. En la web: botón ▶ junto a cada frase, clic en las palabras con glosa y en las palabras en código. Pendiente: grabaciones humanas y revisión auditiva.

## 93. Lote 8, nombres propios, r vibrante en el audio y grabación de voz humana

**Lote 8 (19 términos aprobados):** comedor `pume-kore`, toalla `suna-delo-feke`, abrigo `fure-fadu-bume`, vestido `doma-kalu-bume`, lavar `suna-gase`, regalo `pema-kema`, bolsa `kema-kopa`, cansancio `faro-po-dune`, sueño `sule-moke`, peligro `saku-kasu`, vacuna `sado-fadu-feke`, descansar `faro-gura`, dulce `lena-gume-sabe`, salado `chaga-rela-sabe`, yuca `taro-nelo-fame`, alto `go-gore`, ancho `kado-gore`, vertical `go-gu`, horizontal `taro-tabe`. Se descartaron sala, dormitorio, isla, desierto y capital, que ya existían.

**Nombres propios:** `02_Diccionario/datos/adaptar_nombre.py` aplica la norma de la Gramática 1.1 §14 (reproduce los ejemplos documentados: Pedro → Pedero, Carlos → Karaloso, María → Marea) y genera `nombres_propios.tsv` (52 nombres) y la página *Nombres propios*.

**Audio:** la voz sintética pronunciaba la `r` como una `d` (`tare` sonaba `tade`); ahora usa la `r` vibrante. Para grabar tu propia voz: `03_Material_Ensenanza/Pronunciacion/herramientas/grabar_voz.py` (graba palabra por palabra, recorta, normaliza y guarda en `audio_humano/`; tus grabaciones reemplazan a la voz sintética al regenerar el sitio).

## 94. Glifos 3.4 (rediseño del sistema de escritura)

Los glifos se rediseñaron para que cada uno se distinga a simple vista, incluso torcido, a mano o estirado en una pancarta. Salen de `04_Fuentes/actual_3.3_fuente_y_glifos/OweeSans3_3_Source/glifos_v4.py`: un solo esqueleto de líneas rectas y círculos, dibujado **recto** (Owee Sans, pantalla y pancartas) o con las **esquinas redondeadas** (Owee School, escritura a mano).

- **Sílaba:** consonante grande en el centro + marca de vocal pequeña y suelta, en su lado (a arriba, e izquierda, o derecha, u abajo). El lado sólo refuerza; la vocal se reconoce por su **forma**.
- **Vocales:** a `—` (Ogham, hebreo), e `エ` (katakana), o `○` (omicron griega), u `ᚢ` (runa Uruz). Ver `VOCALES_v4.md`.
- **Consonantes:** p `⊔`, b `⊔` con barra, f `T`, m cuadro con raya vertical, t `Λ`, d `A`, s `Z`, n `Θ`, l `Y`, r `Y` con punto, k `┐`, g `┐` con barra, sh `X`, ch `✱`. La barra al medio marca la sonora (b, d, g). Ninguna consonante es el giro o el espejo de otra (`auditar_glifos_v4.py`).
- **Marcas:** nombre propio `ᚠ` (runa Fehu, antes `=`), nexo de compuesto `‿` (antes una barra baja que se confundía con la vocal a).
- **No cambian:** el romano, los puntos de código (U+E000–U+E03B sílabas, U+E03C nexo, U+E03D nombre, U+E040–U+E049 dígitos) ni los números.
- **Guía de estilo:** `GUIA_DE_ESTILO_v4.md` (rasgo que define cada glifo, qué puede variar, con qué se confunde). Los PDF de especificación (`01_Especificacion`) describen aún la vocal como «extensión direccional» y las familias como pares por cierre o cruce: quedan **desactualizados**.

## 95. Lotes 9 a 14 — vocabulario de hogar, informática, comercio, cuerpo, cocina y campo (aprobados 2026-10-22)

268 términos aprobados (compuestos de raíces existentes más 17 nombres de alimentos adaptados): `02_Diccionario/datos/lotes_9_a_14.md`. Antes de aprobar se comprobó que ningún concepto tuviera dos formas y se evitó el paralelismo (palabras a una letra de otra del mismo tema): se cambiaron unas 50 formas. Cobertura por área (512 conceptos de trabajo): `cobertura_dominios.py` y `.md`. Todo el léxico (1 260 formas) se escribe con los glifos 3.4 (`auditar_palabras_v4.py`). **Audio:** los términos nuevos aún no tienen audio (la síntesis necesita el modelo Piper, que no se pudo descargar); ejecutar `sintetizar_audio.py` en el equipo con el modelo.

## 96. Diccionario descargable y El libro de los ciclos

**Diccionario:** la página *Diccionario* del sitio filtra ahora por todas las áreas (antes faltaban las de los lotes 3–14), muestra el inglés en cada ficha y permite buscar en inglés; incluye la descarga del diccionario completo en `assets/diccionario_owee.tsv` y `.json` (owee, sílabas, clase, español, inglés, área, estado, partes).

**Literatura §11 — El libro de los ciclos:** tres historias (*El universo que respira*, *El agua y la piedra*, *La semilla que esperó*) y 12 sentencias del universo, las plantas y la vida, de referencia filosófica al modo de los libros taoístas pero de autoría original. Solo vocabulario existente.

## 97. Lotes 15 y 16, `kumedo` e interfaz del sitio en Owee

**Vocabulario:** 127 términos aprobados el 2026-10-22 (`02_Diccionario/datos/lotes_15_y_16.md`): `kumedo` = red social (`kume` + `do`, pedida por el autor), ampliación diaria (lote 15) y las palabras para aprender y escribir Owee (lote 16). Léxico: 1 154 formas ampliadas, 1 012 aprobadas.

**Selector ES / Owee / Script:** el sitio traduce al Owee los títulos, las cabeceras de tabla, los botones y las tarjetas de la portada, del curso (niveles y lecciones), de escritura, pronunciación, teclado, descargas, nombres propios y diccionario: `07_Sitio_Web/ui_owee.tsv` (157 textos, validados contra el léxico con `validar_ui_owee.py`). Script pinta los glifos desde el romano; Owee muestra el romano; ES restaura el original; el modo se conserva al cambiar de página. La prosa larga (explicaciones de gramática, matemáticas, física…) sigue en español: Owee todavía no tiene vocabulario ni sintaxis para traducirla con fidelidad. Probado en un navegador con `07_Sitio_Web/probar_idiomas.py` (todas las páginas, los tres modos, ida y vuelta Script → romano).

## 98. Ronda 1 de la interfaz en Owee (prosa de aprendizaje)

El sitio tiene ahora **228 textos en Owee** (`07_Sitio_Web/ui_owee*.tsv`, validados con `validar_ui_owee.py`): títulos, tarjetas, cabeceras, etiquetas en negrita de las lecciones (*Fíjate*, *Respuestas*, *Ejercicios*…) y la **prosa de aprendizaje** de la portada, el curso, escritura, nombres, calculadora, teclado, las cuatro páginas de niveles (objetivos y reglas principales) y la pronunciación (reglas de oro). Son **borradores en frases cortas** con el vocabulario existente: el nombre del sitio se escribe `Ouee` (decisión del autor). Quedan en español, a propósito, las **glosas** (la traducción de cada palabra o frase Owee es lo que enseña la página), las instrucciones técnicas de instalación y las explicaciones largas de gramática, matemáticas, física, química, astronomía e informática: necesitan vocabulario de metalenguaje que aún no existe. Cobertura: 474 de 1 447 textos (títulos, etiquetas, párrafos y listas) de las páginas públicas.

## 99. Lote 17 (gramática), nombre del sitio y ronda 2–3 de la interfaz en Owee

**Lote 17:** 26 términos de gramática aprobados (`02_Diccionario/datos/lotes_17.md`) para traducir las reglas: vocativo, demostrativo, cuantificador, negativo, compuesto, guion, espacio, acento, intensidad, comparación, interrogativo, relativo, subordinación, saludo, cortesía, puntuación, préstamo, excepción, pronombre, conjunción, modificador, sujeto y objeto gramaticales…

**Interfaz:** 342 textos en Owee. Ronda 2: títulos y reglas principales de la Gramática y la Pronunciación. Ronda 3: títulos de las guías de Matemáticas, Física, Química, Astronomía e Informática. Los menús desplegables (Aprender, Ciencias), el nombre del sitio (`Ouee`: glifos en Script, `Ouee` en Owee) y la etiqueta del selector van ahora en los tres modos; la etiqueta del selector usaba una fuente del sistema y se veía como cuadros en algunos navegadores. Orden elegido para seguir: Gramática y Pronunciación (núcleo del aprendizaje) → niveles → Ciencias → Literatura.


## §100 — Ronda 4 de traducción de la interfaz (2026-10-22)
- `07_Sitio_Web/ui_owee_ronda4.tsv`: 28 resúmenes cortos en Owee de párrafos de informática, astronomía, física, química y matemáticas (370 textos de interfaz en total, 0 problemas del validador).
- `validar_ui_owee.py` y `probar_idiomas.py`: símbolos admitidos ampliados (unidades, elementos, variables, URL/Git/Python/GitHub).
- Prueba de navegador: 0 fallos (ES/Owee/Script en todas las páginas).

## §101 — Ronda 5 de la interfaz en Owee y lote 18 (2026-10-22)
- **Lote 18** (10 términos aprobados: 7 compuestos y 3 raíces nuevas de 2 sílabas, a petición): `lena-reka-beka` poema, `saro-lare` proverbio/sentencia, `meto` mito (raíz nueva; `fonu` desde el lote 19), `rena-lare` filosofía, `raga-kola` tabla, `reshu` resumen (raíz nueva), `fobo` fábula (raíz nueva), `pado-beka` borrador, `dese-kare` aprobado, `pose-foma` orden (ver `02_Diccionario/datos/lotes_18.md`). `reka-pema` (responder) se reutiliza para «respuesta»: no se creó sinónimo.
- Nombres de lenguas adaptados: Español → `Esepaneolo`, Inglés → `Enegelese`.
- `07_Sitio_Web/ui_owee_ronda5.tsv` (títulos, índices laterales, resúmenes de párrafos de Matemáticas, Química, Astronomía, Informática, Gramática, Pronunciación, Literatura, cabeceras de tablas) y `partes_owee.tsv` (las columnas «átomo + masa» se traducen solas a «ganu + gama»).
- El traductor ahora alcanza párrafos que contienen palabras Owee con glifo (`<span class="o">`), el pie de página y los títulos «Nombre — Título (nota)».
- El validador acepta compuestos con guion cuando cada parte está en el léxico; símbolos admitidos: sin, cos, tan, Script, PDF no.
- Corregido el texto de Informática («Estado: aprobada» ya no dice «Ninguno está aprobado»).

## §102 — Paquetes .deb (2026-10-22)
- `08_Integracion/linux/build-debs.sh` genera ahora en `paquetes/` (versionado en Git): `fcitx5-owee_1.2-3_amd64`, `fonts-owee_3.4-1_all`, `owee-locale`, `owee-numerals`. El teclado se compiló con `libfcitx5core-dev` 5.1.7, se instaló con `dpkg -i`, el addon carga (`dlopen`) y la prueba del analizador pasa. Guía: `08_Integracion/linux/INSTALAR_fcitx5-owee.md`; los .deb también salen en Descargas del sitio.
- Mito, fábula y resumen pasan de compuestos a raíces: `meto` (hoy `fonu`, §104), `fobo`, `reshu` (distancia ≥ 2 con toda raíz de 2 sílabas).

## §103 — Logo de Owee (2026-10-22)
- `06_Logo/`: el koi del autor con «ouee» en Owee Script (trazados reales de Owee Sans, color crema del pez) encima de la cabeza; SVG, PNG 1024–32 y `construir_logo.py`.
- Usos: cabecera y portada del sitio, favicon y manifiesto de Owee Pad, icono del método de entrada en el teclado Fcitx5 (`fcitx-owee`, `fcitx5-owee_1.2-3`), README.

## §104 — Lote 19: raíces propias en lugar de nombres adaptados del español (2026-10-25)

- **Decisión del autor:** ninguna palabra Owee debe parecer una palabra española. Los 37 alimentos y animales que eran nombres adaptados (`tomate`, `sanaorea`, `lechuga`, `uba`, `koneko`…) y la raíz `meto` (mito) se sustituyen.
- **40 términos aprobados** (18 raíces nuevas, 22 compuestos): compuesto cuando una descripción con raíces existentes basta (`rale-nede-fame` tomate, `suna-nelo-fame` sandía, `bore-nobe` café, `tabu-nelo` trigo, `mugo-tame` choclo, `ruma-sone-loke` conejo, `ruma-nelo-lena` abeja); raíz nueva cuando no (`nolu` cebolla, `shuko` zanahoria, `shefa` limón, `nugu` uva, `lufo` naranja, `kupu` quinua, `fonu` mito…). Nueva raíz de clase `dobu` (legumbre) con frijol, arveja, garbanzo, haba y lenteja por color y tamaño.
- **Norma derivada:** la adaptación fonológica (Gramática 1.1 §14) queda para **nombres propios** (personas, lugares, marcas); los nombres comunes —también los de alimentos y especies— se forman con raíces Owee.
- Detalle y tabla antes/ahora: `02_Diccionario/datos/lotes_19.md`.

## §105 — Documentos PDF rehechos en la versión actual (2026-10-25)

- Los 14 PDF heredados (Base 1.0, Escritura 3.0, diccionarios 1.0, cuadernos 1.0, caligrafía 0.2, matemáticas 1.0/2.0, física 2.0) usaban la escritura anterior (vocal alrededor de la consonante) y el vocabulario 1.0. Se conservan en `versiones_anteriores/` y se sustituyen por documentos generados desde fuentes `.md` con Owee Script 3.4 en línea, la Gramática 1.1 y el léxico actual (lote 19 incluido).
- Nuevos: Especificación normativa 2.0, Escritura y glifos 3.4, Diccionario 2.0 (generado del léxico: base, áreas e índice español → Owee), Curso por niveles 2.0, Cuaderno infantil 2.0, Cuaderno intermedio 2.0, Cuaderno conversacional 2.0, Tutorial para familias 2.0, Caligrafía escolar 3.4, Matemáticas 2.0 (guía y cuaderno escolar) y Física 2.0.
- Los cuadernos usan `<!--copiar …-->` (hojas de caligrafía), `<!--lineas N-->` y `<!--pagina-->`; las cuentas se comprueban al generar y las palabras de los bloques Owee se validan contra el léxico (`verificar_todo.py`). Los nombres propios (mayúscula) se validan solo por fonología.
- `make_pdf.py` imprime con una copia de fontconfig sin `owee-numerals`, para que las cifras del texto en español no salgan con dígitos Owee en equipos que tienen las cifras Owee en todo el sistema.

## §106 — Lote 20: norma de practicidad y palabras de cada día (2026-10-25)

- **Problema:** muchas palabras cotidianas eran compuestos de 5–6 sílabas (`ruma-kuna-gume` pollo, `te-loda-kelo` hoy, `rale-nede-fame` tomate): «quiero comprar 3 tomates, 2 lechugas, 4 sandías y un plato de conejo» ocupaba 40 sílabas. Faltaban además personas (hombre, mujer, niño, niña), saludos e invitaciones, ropa, tecnología del hogar, internet y correo, viajes, jardinería, animales salvajes e insectos.
- **Norma de practicidad (decidida):** lo que se nombra cada día tiene una **raíz corta**: 2 sílabas para lo más frecuente y, de forma excepcional, 3 sílabas cuando ya no caben raíces de 2 sin confundirse al oído; los derivados se forman con **2 elementos**. Los compuestos de 6 sílabas quedan para lo técnico o poco frecuente.
- **Lote 20:** 179 raíces nuevas y 71 compuestos; 100 formas largas sustituidas en el léxico, el curso, la interfaz y las traducciones. Ejemplos: `fusu` día (`te-fusu` hoy, `mu-fusu` semana), `mopu` hombre, `bufu` mujer, `nofo` niño/a (`nofo-mopu` niño, `nofo-bufu` niña), `botu` perro, `pegu` teléfono, `geru` coche, `muru` tomate, `meka-rela` bluetooth, `sura-rela` wifi, `lena-fusu` buenos días.
- La misma frase ocupa ahora 24 sílabas. Detalle y tabla antes/ahora: `02_Diccionario/datos/lotes_20.md`.

## §107 — Lote 21: conversación, oficios y relatos; elementos químicos (2026-10-25)

- **Objetivo:** poder escribir cartas, libros de ciencias, literatura y fantasía, y conversar en el trabajo. Una medición con 27 áreas (1 143 conceptos de uso diario y profesional) dio un 93 % cubierto; lo que falta se cubre casi siempre con una raíz-concepto (`beka` escribir, `sado` sano).
- **127 términos aprobados:** 21 raíces nuevas y 106 compuestos de 2 elementos: palabras de enlace (`pa-pa` muy, `fese-po` casi, `te-fese` ya, `balo-ke` aunque, `pu-le` pronto, `sufugo` quizás), verbos (`delo-to` llevar, `delo-de` traer, `mena-no` olvidar, `lore-lu` extrañar), adjetivos (`lafe-pa` bueno, `lafe-po` malo, `loke-lena` bonito), cartas, literatura (`lodu-palo` capítulo, `sone-se` rima), fantasía (`fokoro` magia, `ruma-pore` dragón, `bade-kuma` castillo), trabajo, salud, sociedad y metales.
- **Ya no caben raíces de 2 sílabas** que respeten la distancia ≥ 2: desde este lote las raíces nuevas son de 3 sílabas (caso excepcional previsto en la norma de practicidad, §106).
- **Elementos químicos (decisión, opción B):** símbolo internacional + nombre propio adaptado (`Okesekeno` O, `Karabono` C); los metales de uso diario tienen raíz propia (`patofe` oro, `pafade` plata, `menedu` hierro, `nopabu` cobre).
- Detalle: `02_Diccionario/datos/lotes_21.md`.

## §108 — Lote 22, decisiones cerradas y propuestas sin GitHub (2026-10-25)

- **Lote 22 (131 términos aprobados):** estudio y profesiones (niveles 2 y 3 del plan de áreas): biología, clima, historia, derecho y política, economía y finanzas, artes, música, filosofía, medios, medicina, ingeniería, energía, deporte, seguridad; 9 raíces nuevas de 3 sílabas (virus, hongo, reptil, anfibio, guitarra, piano, violín, nadar, ajedrez) y el resto compuestos de 4 sílabas. Detalle: `02_Diccionario/datos/lotes_22.md`.
- **Decisiones cerradas:** puntuación internacional también en Owee Script, con nombres Owee para cada signo; notación matemática internacional; los símbolos de código se leen por su nombre Owee; Gramática 1.1 confirmada por completo; elementos químicos (lote 21).
- **Cobertura:** 43 áreas y 1 489 conceptos de uso diario, de estudio y profesional; Swadesh-100 y la lista básica de 114 conceptos, sin faltantes.
- **Contribuir sin GitHub:** la página «Crear palabras» guarda las palabras del usuario en su navegador («Mis palabras»), las descarga y las envía por correo (dirección configurable en `CORREO_PROPUESTAS`) o como *issue* de GitHub. Guía en `CONTRIBUTING.md` y en la lección 3.8.
- **Curso:** lecciones 2.13–2.15 (personas y fiestas, día y tecnología, viajes, trabajo y palabras de enlace) con el vocabulario de los lotes 20–22.

## §109 — Certificación, exámenes y maestros (2026-10-25)

- **Niveles:** ruta infantil (Infantil 1 Semilla 5–7 años, Infantil 2 Brote 8–9, Infantil 3 Árbol 10–12, equivalente al Nivel 1) y ruta de jóvenes y adultos (Nivel 0 Inicial, 1 A1, 2 A2, 3 B1, 4 Dominio B2), cada uno con sus materiales.
- **Exámenes:** partes Escuchar, Leer, Escribir, Gramática y vocabulario, Hablar, Números (infantil y niveles 0–1) y Explicar y crear (nivel 4); aprobado con 70 % del total y 50 % en cada parte; en la ruta infantil no se suspende (las partes no logradas quedan «en camino»). Exámenes modelo con clave en `03_Material_Ensenanza/Certificacion/`.
- **Maestros:** infantil (Nivel 3 + didáctica infantil + 10 sesiones supervisadas) y de jóvenes y adultos (Nivel 4 + didáctica + 15 sesiones); **examinadores**: maestros con 20 alumnos o 1 año y 85 % en evaluación; certifican hasta el nivel inferior al suyo. Certificación gratuita; código de conducta; renovación de maestros cada 3 años.
- **Registro público** de certificados (código `OWEE-AAAA-NNNN`) y **certificado imprimible** en el sitio; un certificado solo vale si su código está en el registro.
- **Lote 23:** `lare-sena` certificado, `mede-nara` examinador, `nelo-tame` brote, `fela-foma` didáctica, `fela-dure` clase.

## §110 — Modo Owee Script legible y portafolio de maestros (2026-10-25)

- **Interfaz en Owee Script:** los glifos ocupan menos de la mitad de la caja de la letra; en el modo Script del sitio se escalan respecto del texto que reemplazan (×2,2 en párrafos, ×1,9 en menú y títulos) para leerse tan grandes como el español.
- **Portafolio de maestros (requisito previo):** artículo en el blog de oweeme.com escrito **solo en Owee** (romano, Owee Script o ambos, sin traducción) sobre lo aprendido, la experiencia y su aplicación —300 palabras para maestro infantil, 600 para adultos, 800 para examinador— y un video en YouTube enseñando o hablando en Owee. Los enlaces se publican en el registro de certificados.
- **Propuestas por correo (2026-10-25):** las palabras nuevas y las solicitudes de examen se envían a hector@oweeme.com (asuntos «Idioma Owee: nueva palabra» e «Idioma Owee: examen de nivel»); la página «Crear palabras» prepara el correo con la palabra, su significado, sus partes y cómo la usaría quien la propone.

## §111 — Lote 24 de informática y cierre de provisionales (2026-12-13)

- **Lote 24 (informática/SO):** 132 compuestos nuevos y 24 glosas ampliadas, sin raíces nuevas; analizador `02_Diccionario/datos/analizar_it.py` (fonología, partes, choques, vecinos acústicos) y medidores de cobertura `cobertura_it.py` y `escritorio/cobertura_interfaz.py` (palabras reales de 521 programas: 49 % → 57 %).
- **Contexto en la interfaz:** el glosario lleva columna `contexto` (gettext `msgctxt`); «Mouse» sin contexto es el dispositivo y con contexto «animal» es `batupu`.
- **Provisionales cerrados:** `mene`, `tune`, `rane`, `sare`, `lafe`, `kulo`, `kale` pasan a ESTABLE. Ninguno choca con otra forma (revisión de vecinos y de glosas) y el reconocedor fonético oyó `kulo` y `kale` con puntaje 1.00. `lafe` queda como «calidad / valoración» (neutro); lo positivo es `lafe-pa`.
- **Audio:** voz femenina neutra (es_MX (Piper, alta calidad), mejor de 6 tomas por forma, verificada con reconocedor de fonemas); reemplaza la voz masculina anterior. Herramientas en `03_Material_Ensenanza/Pronunciacion/herramientas/` (`generar_audio_verificado.py`, `narrar.py` para poemas y relatos).

## §112 — Lote 25 narrativo y primer relato del universo (2026-12-13)

- **Lote 25:** 15 compuestos de narrativa y filosofía sin raíces nuevas (`suma-kema` ser vivo, `suma-no`, `salo-lobe` sombra, `sura-kelo` respirar, `saku-duma` huir, `duma-kera` perseguir, `ruma-delo` cazar, `luma-pado` descubrir, `pelo-reka` prometer, `kefe-lore` cuidar, `dure-fese` eterno, `pa-po-se` equilibrio, `lare-malo` sabiduría, `dare-no` dejar ser, `moke-lafe` conveniencia) y glosas ampliadas `suma-pado` nacer, `suma-gune` morir. Propuesta en `propuestas_it_lote25.tsv`; 0 errores del analizador. Quedan VERIFICADAS hasta que el autor las apruebe.
- **Relato 12.1 «Suma tera-fese — La vida, siempre»** (Literatura y Poesía §12): relato de creación sin creación; la vida estuvo siempre, no hay bien ni mal y cada ser hace lo que le conviene. Narración en audio en `03_Material_Ensenanza/Pronunciacion/audio_obras/`.

## §113 — Lote 26, cuento 12.2 y reproductor de relatos (2026-12-14)

- **Lote 26 (18 compuestos, 0 raíces nuevas):** mensajes del sistema (`dese-gura` aceptar, `dese-no` cancelar, `te-pode` listo, `kare-mora` válido, `pu-nado` siguiente, `pe-duma` atrás, `gura-dure` cargando), seguridad (`kose-bosa` fuga, `gade-tare-no` suplantación, `kume-tare-no` estafa, `kare-lodu` auditoría) y programación (`rela-pode` compatibilidad, `gule-kade-no` obsoleto, `kema-rela` fusión, `loka-fena` despliegue, `se-tera-no` asíncrono, `kore-fese` ámbito, `sena-kore` referencia); `doke-duma` amplía su glosa a «transferencia / tráfico de datos». El analizador descartó 4 propuestas que ya existían (compilar, depurar, refactorizar, rechazar).
- **Relato 12.2 «Naku re mune»** (el niño y la luna) con diálogo y promesa; narrado en `audio_obras/`.
- **Sitio:** las obras narradas de `audio_obras/` llevan reproductor bajo su título en Literatura.
- **Cobertura:** informática 39 % de los conceptos; palabras reales de interfaz 57,6 %. Hallazgo: añadir átomos sueltos sube poco (≈0,5 puntos por lote); el 80 % exige atacar las ≈900 palabras más frecuentes (modo, activar, ubicación, directorio…) y fijar la regla de préstamo para siglas y nombres.

## §114 — Lote 27 con las apps del equipo del autor y préstamos técnicos (2026-12-14)

- **Fuente de medida ampliada:** `cobertura_interfaz.py` ahora lee también los textos en español de Chrome, Vivaldi, Yandex, Brave, VS Code, Signal, OnlyOffice y Etcher (archivos `es.pak`, solo textos de interfaz; no se leen perfiles ni historial). Total: 530 programas, 209 412 apariciones de palabras. La comparación con alias de acentos y formas verbales sube la cifra base a 62,1 %.
- **Lote 27:** 23 compuestos nuevos (navegar `rela-duma`, fijar `kefe-fena`, seguir `duma-ko`, multimedia `remu-sone`, contenido `kopa-kema`, personalizar `gade-dare`, incógnito `gade-kose`, proteger `fadu-dare`, acceder `nado-duma`, ordenar `raga-dare`, destino `to-kore`, flecha `duma-sena`, rejilla `kola-raga`, desbloquear `fadu-bure`, invertir `go-gu-telo`, conmutar `bure-kose`, incluir `bo-fena`, reducir `po-dare`, aumentar `pa-dare`, nodo `rela-kore`, fotograma `remu-palo`, gestionar `bade-dare`) y 22 glosas ampliadas de formas ya existentes (activar, habilitar, buscar/búsqueda, actualización, traducir, directorio, bloqueo, desplazamiento, finalizar, impresión…).
- **Préstamos técnicos:** `prestamos_tecnicos.py` genera `prestamos_tecnicos.tsv` con 64 marcas y siglas (Google → `Gugolo`, KDE → `Kadee`, URL → `Uereele`…) por la regla del sonido de la Gramática §14; cuentan como cubiertas, no son palabras del léxico.
- **Cobertura de interfaz: 69,1 %** (faltan ≈ 380 palabras para el 80 %). Lo que más falta: `modo`, `ubicación`, `uso`, `mantener`, `establecer`, `rotar`, `convertir`.
- **Pendiente de decisión del autor:** `propuestas_alias_raices.tsv` propone ampliar las glosas de 7 raíces estables con sinónimos (mode, kore, kade, telo, fena, kefe, loda); no se aplicaron porque tocan raíces estables.

## §115 — Sinónimos de raíces aprobados y página de revisión de palabras (2026-12-14)

- **Decisión del autor:** se amplían las glosas (no las formas) de 7 raíces con sinónimos: `mode` manera / método / **modo**, `kore` lugar / **ubicación**, `kade` usar / **uso** / **utilizar**, `telo` cambiar / **modificar** / **convertir**, `fena` poner / **establecer**, `kefe` sostener / soporte / **mantener**, `loda` rotación / **rotar**. Cobertura de interfaz: 70,1 %.
- **Página «Revisar palabras nuevas»** (`07_Sitio_Web/servidor_local.py`, solo local y de solo el autor): lista las palabras VERIFICADAS con audio y botones Aprobar / Cambiar (forma o significado) / Rechazar. Guarda en `decisiones_autor.tsv`; «Aplicar decisiones» ejecuta `aplicar_decisiones.py` (aprobadas → `aprobadas.txt`, cambios y rechazos → `ciencias_fuente.py`) y regenera léxico, inglés y sitio. Protección de la base: solo se pueden decidir palabras VERIFICADAS; las APROBADAS y las raíces estables no se tocan, y una forma usada como parte de otra no se puede renombrar ni rechazar.

## §116 — Lote 28 (2026-12-14)

- **Lote 28:** 27 compuestos nuevos (organización `naro-foma`, esquema `dore-remu`, gráfico `banu-remu`, índice `sena-raga`, formulario `doke-gura-tabe`, dibujar `remu-dare`, alinear `se-pose`, intervalo `dase-tera`, forzar `faro-dare`, decodificar `sena-bure`, adicional `pa-palo`, por defecto `pado-mode`, comportamiento `dare-mode`, plantilla `foma-dore`, superior `go-kore`, inferior `gu-kore`, reciente `pe-tame`, ruido `sone-dabo`, desenfoque `paku-bosa`, lienzo `remu-tabe`, transparente `salo-nado`, analizar `palo-karo`, agrupar `seta-dare`, dividir `palo-dare`, capturar `remu-delo`, llovizna `kuna-suna-po`, encabezado `tume-beka`) y 25 glosas ampliadas. El analizador mostró que 11 de las 38 propuestas iniciales ya existían con otro nombre (umbral, grabar, sensor, dueño, advertencia, enfocar, sugerencia, noticia, resumen, visible, minúscula): se ampliaron sus glosas en lugar de crear sinónimos.
- **Medida:** cobertura de interfaz 73,0 % (se excluyen de la cuenta auxiliares, cuantificadores y textos en inglés sin traducir, que no son vocabulario de contenido). Faltan ≈ 270 palabras para el 80 %.
- **Pendiente del autor:** cuatro raíces más en `propuestas_alias_raices.tsv` (`lodu` leer, `beka` escribir, `dare` crear, `moke` necesitar).

## 117. Lote 29: aprobaciones del autor y medidas, direcciones y acciones de interfaz

- Las 214 palabras VERIFICADAS fueron aprobadas por el autor desde la página de revisión (decisiones aplicadas; estado APROBADA: 1677). Observación del autor: algunos sonidos no convencen; se revisarán con `revisar.txt`.
- 37 compuestos nuevos (área, máximo/mínimo, edición, original, marco, espaciado, habilidad, digital, transformación, conducir, codificación, aparecer, saturación, grabación, cian, magenta, definir, asignar, coincidir, flotar, aislado, encargado, logotipo, distribución, especificar, pulgada, grados…) y 18 glosas ampliadas (izquierdo/derecho, factor, proporción, girar, voltear, lateral, república, solicitar, escoger, inspeccionar, trayecto…). 2089 formas con inglés.
- Cobertura de interfaz real: 73,0 % → 75,4 % (faltan ≈182 palabras para el 80 %).
- Pendientes de aprobación del autor: alias de raíces lodu (leer), beka (escribir), dare (crear), moke (necesitar), daro (funcionar), kume (intercambiar) y kume-fedo (transacción).
- Aplicados con aprobación del autor: lodu «leer», beka «escribir», dare «crear», moke «necesitar», daro «funcionar», kume «intercambiar», kume-fedo «transacción». Cobertura de interfaz 75,8 %.

## 118. Lote 30: formas conjugadas, préstamos y palabras frecuentes de interfaz

- `cobertura_interfaz.py`: las formas conjugadas cortas (crea, usa) y los sustantivos en -ción/-ador remiten ahora a su verbo (ampliación → ampliar).
- 7 compuestos nuevos (directo, selector, principal, actividad, marcar, ortografía, chubasco), 8 glosas ampliadas (programador/desarrollador, filtrar, emergente, desplazarse, incorrecto, visualizar, omisión) y 22 préstamos más (JavaScript, Ctrl, DVD, SSL, Firmware, Tor…).
- Cobertura de interfaz 75,8 % → 77,7 % (faltan ≈95 palabras para el 80 %).
- Pendiente de aprobación: `mora` «existir» (raíz base; no aplicada).

## 119. Lotes 31-32 y auditoría

- Autor aprueba `mora` «existir». Medidor: verbos con cambio de raíz (elige, introduce) y gerundios cortos (usando).
- Lote 31: 28 compuestos (recordar, profundidad, recomendar, contener, resaltar, heredar, atributo, identificador, restricción, transporte, contraer, centrar, liberar, dinámico, variación, subtítulo, segmento, trazar, agregar, paisaje, esquina, continuo, vincular…) y glosas ampliadas (previo, necesario, tipografía, deshacer/revertir, rectángulo, reflejo, compatible, redimensionar). Lote 32: 8 compuestos (general, falta, encima, debajo, contribución, preparar, generar, dígito) y glosas (medio, corregir, admitir, deshabilitar).
- Cobertura de interfaz 77,7 % → 79,8 % (faltan ≈5 palabras para el 80 %).
- Auditoría: 2132 formas; sin duplicados, sin fonología inválida, sin compuestos de más de 3 elementos, todas las partes existen, 100 % con audio e inglés. Se corrigieron 3 glosas repetidas (apariencia, desplazar, descripción). Quedan 24 glosas compartidas entre dos formas, casi todas preexistentes y de sentido distinto según contexto (ratón, clase, ruta…).

## 120. Lote 33: consola, sistema y seguridad

- El autor aprobó las 80 palabras nuevas de la página de revisión (APROBADA: 1757).
- 9 compuestos (contar, absoluto, comodín, intérprete, región, público, caducar, remoto, automático) y glosas ampliadas (comparar, unir, concatenar, fuente, listar, paquete, permitir). Muchas propuestas ya existían con otra forma y se resolvieron ampliando glosa.
- Conceptos de informática: 41 % → 42 % (438 hay, 237 componibles, 360 faltan de 1035). Interfaz real: 79,9 %.
- Áreas más débiles: servidores (17 %), web y nube (20 %), móviles (23 %), aplicaciones cotidianas (35 %), bases de datos (33 %).

## 121. Lote 34: servidores, web, móviles y datos

- Aprobadas 9 palabras del lote 33 (APROBADA: 1766).
- 12 compuestos (alojar, blog, reseña, seguidor, redundancia, inactividad, periódico, serializar, integridad, estadística, correlación, brújula) y glosas ampliadas (equilibrio/balancear, favorito, phishing). Las propuestas restantes ya existían (restaurar, recuperar, perder) y se resolvieron ampliando glosas.
- Conceptos de informática: 42 % → 43 % (444 hay, 239 componibles, 352 faltan). Servidores 20 %, web 27 %, móviles 23 %, datos 35 %.

## 122. Lote 35: raíz «relación», «denegar» y hardware/aplicaciones; interfaz al 80 %

- Aprobado por el autor: `rela` también «relación» y `nado-kose` también «denegar / denegado».
- 7 compuestos (pantalla táctil, sobrecalentamiento, temporizador, recordatorio, carrito de compras, encuesta, juguete) y glosas ampliadas (puerto USB→puerto de red, huella, agenda).
- Cobertura de interfaz real: **80,0 %** de las apariciones (objetivo alcanzado). Conceptos de informática: 44 % (451 hay, 241 componibles, 343 faltan).

## 123. Lote 36: programación, edición, red

- Aprobadas las 19 palabras del lote 35 (APROBADA: 1785).
- 9 compuestos (sintaxis, generador, celda, negrita, cursiva, subrayado, párrafo, enrutador, virtual) y glosas ampliadas (invitado, consentimiento, fórmula, retroceder, adelantar, robótica, recomendación, compilador).

## 124. Lote 37: mensajes de estado, escritorio y archivos

- 7 compuestos (animación, lanzador, inválido, restablecer, multitarea, salvapantallas, completado) y glosas ampliadas (pausado, disco duro, comprimido, dañado, vaciar, clic); 9 préstamos más (Intro, Escape, Dron, Hash, Chip…). Las 9 palabras del lote 36 siguen pendientes de revisión del autor.

## 125. Lote 38: shell y commit (decisión del autor)

- `dare-reka-nado` = shell («entrada de órdenes», propuesta del autor); `tera-dore-fena` = commit; glosas ampliadas: respaldo (`dare-se-fadu`), firewall (`rela-fadu`).

## 126. Lote 39: revisión de otras áreas (vida diaria, personas, naturaleza)

- Aprobadas las 18 palabras de los lotes 37-38 (APROBADA: 1803).
- Revisión de 1489 conceptos de uso diario en 44 áreas: 1436 cubiertos (96 %); faltan 53, casi todos huecos de glosa (la palabra existe con otra forma). 6 compuestos nuevos (feliz, peinar, belleza, obra, plantar, encuentro) y 9 glosas ampliadas (desayunar, estudiante, roca, guantes, gemelos, creencia, herido, sueldo).
- Pendiente de aprobación del autor (glosas en palabras base): tare «verdadero», kare «correcto», pode «posible», sado «sano», bure «abierto», kose «cerrado», se «igual / mismo», reka «decir», suma «vivir», kasu «porque», nume «desear», lore «cariño», gune «final», pado «principio».

## 127. Catorce glosas de palabras base aprobadas y revisión de conflictos

- Aprobado por el autor: tare «verdadero», kare «correcto», pode «posible», sado «sano», bure «abierto», kose «cerrado», se «igual / mismo», reka «decir», suma «vivir», kasu «porque», nume «desear», lore «cariño», gune «final», pado «principio». Se comprobó antes que ninguna de las alternativas estuviera en otra palabra.
- Revisión global: sin duplicados ni fonología inválida; se resolvieron dos glosas repetidas (automático: meka-ko / meka-mode → «modo automático»; comprimir: doke-gore-po / po-gore). Quedan glosas compartidas preexistentes de sentido distinto por contexto.
- Aviso abierto: `gogu` (foto) y `go-gu` (vertical) suenan igual sin guion (solo difiere el acento); pares de raíces a un fonema que conviene vigilar: sade/sado (sol/salud), sare/saro, pade/pado/bade, mede/mode, kare/kade, dare/daro/tare. No se tocan raíces estables.
- Aprobadas las 6 palabras del lote 39. El autor decide dejar gogu / go-gu como están (el acento y la pausa las distinguen).

## 128. Relato 12.3 «La viajera y el mensaje»

- Tercer relato del universo Owee, primero de vida diaria con tecnología (tren, teléfono, mapa, recordatorio) con la protagonista *Rosa* (nombre por el sonido). Un solo `pe`, cierra con la imagen de 12.2 («el cariño no se toma, se recibe»). Validado con `validar_owee.py`.
- Narración con voz femenina (66,7 s; 27 de 38 frases marcadas para oído humano) y reproductor en el sitio local.
- Faltó vocabulario: mirar, decidir, olor, sonreír (se resolvió con `luma` y `dese dare`).

## 129. Lote 40: vocabulario de los relatos

- 9 compuestos: decidir, olor, ola, orilla, asomarse, pasear, susurrar, gritar, nostalgia; glosas ampliadas: fruto, sonreír, risa, neblina, atardecer. Pendiente de aprobación del autor: `luma-salo` también «mirar» (palabra base).
- Nombres propios: el autor pidió adaptar nombres de personas de su entorno; se muestran en la conversación y no se guardan en el repositorio (es público).

## 130. Aprobaciones y primer esbozo del mundo de Owee

- Aprobadas las 8 palabras del lote 40 y `luma-salo` «mirar» (APROBADA: 1818). Primer esbozo del mundo en `03_Material_Ensenanza/Literatura_Poesia/Mundo_Owee_0.1.md` (principios, 6 lugares, 6 personajes, plan de textos 12.4–12.8).


## §131. Texto 12.4 «Naku sule» (canción de cuna), 2026-12-15

Cuarto texto del mundo de Owee: canción de cuna sin marcador de tiempo, con vocabulario ya existente (no se añadieron palabras). Validado con `validar_owee.py` («OK: todo valido»). Audio en `audio_obras/12_4_*` (31,7 s; 6 de 16 frases marcadas para oído humano). El autor aprobó los nombres propios de su lista (archivo local no publicado `Nombres_Owee_privado.md`); los relatos públicos usan solo personajes inventados.

## §132. Epopeya 12.5 «Ku re nuse» (Los seis y el vacío), 2026-12-15

Mito mayor del mundo de Owee, de inspiración taoísta: del vacío (`nuse`) salen la luz y la oscuridad; los seis poderes (tierra, agua, fuego, aire, luz, oscuridad) disputan el mando, el fuego se gasta, el agua cede, la vasija enseña que se usa el vacío, y los seis forman un círculo que vuelve al vacío. Solo vocabulario existente; validado («OK: todo valido»). Audio 132,7 s en `audio_obras/12_5_*` (36 de 71 frases marcadas para oído humano). Palabras que se echaron de menos (candidatas a lote): dios/deidad, ceder/humildad, cada uno, rodear.

## §133. Los dioses de Owee (canon del autor) y ajuste del 12.5, 2026-12-15

El autor definió a los dioses: crean y destruyen formas pero no dan vida (la vida les da vida); nunca mueren, solo se debilitan; se alimentan de olores ofrecidos; toman forma de río, fuego, montaña o animal, nunca de humano; hablan por señales; pueden ser guardianes que avisan sin tocar; encarnan sin poderes y olvidan que fueron dioses; el humano decide antes de morir si reencarna (aleatorio, nunca misma época/región); un humano puede llegar a ser dios en casos especiales; ser dios es un castigo autoimpuesto. Recogido en `Mundo_Owee_0.1.md` §6 (con propuestas mías pendientes de aprobación). El 12.5 se ajustó para que nada «termine» (todo se debilita/fortalece) y se regeneró el audio (135,9 s; 35 de 76 frases marcadas).

## §134. Lote 41 y leyenda 12.6 «Kefe-kema re noke-pore», 2026-12-15

Lote 41 (9 palabras, VERIFICADAS hasta que el autor las apruebe): noke-pore incienso, noke-pema ofrenda/ofrecer, kefe-kema guardián, suma-dore encarnar, pe-suma-dore reencarnar, dema-reka advertir, nado-pema ceder, po-gade-dune humildad, selo-duma rodear. «Dios» ya existía como `kuna-nara` (glosa ampliada a «deidad / dios»). Leyenda 12.6 (guardián y incienso) con audio de 48,9 s (8 de 24 frases marcadas). Audio de las 9 palabras generado.

## §135. «Dios» = fonu-kema, lote 41 aprobado y leyenda 12.7, 2026-12-15

El autor decidió que «dios» es `fonu-kema` (ser sagrado; nunca humano, solo puede parecerlo como espejismo) y que `kuna-nara` pasa a nombrar al humano al que se llama «dios» por un talento (finanzas, informática, apuestas…). Aprobadas las 9 palabras del lote 41; `fonu-kema` queda VERIFICADA a la espera de su visto bueno. Leyenda 12.7 «Fonu-kema re suma» (el dios que encarna, olvida, vive y muere como persona; la incógnita de «ser parte de la vida» queda abierta), audio 45,9 s (11 de 26 frases marcadas). Pendiente de decisión: `pore-nara`, `suna-nara`, `taro-nara`, `sura-nara`, `suma-nara`, `sade-nara`, `mune-nara`, `suma-gune-nara` (deidades) y `kuna-nara-kuma` (iglesia) aún dicen «deidad»/«persona».

## §136. Las deidades pasan a `fonu-kema`, 2026-12-15

Por indicación del autor, las deidades dejan de llevar `nara` (persona): pore-fonu-kema (fuego), suna-fonu-kema (agua), taro-fonu-kema (tierra), sura-fonu-kema (aire), suma-fonu-kema (vida), sade-fonu-kema (sol), mune-fonu-kema (luna), gune-fonu-kema (muerte/fin) y fonu-kema-kuma (iglesia, casa del dios). Sustituyen a pore-nara, suna-nara, taro-nara, sura-nara, suma-nara, sade-nara, mune-nara, suma-gune-nara y kuna-nara-kuma. Actualizados la §9 de la Literatura y los poemas que las usaban. Audio de las 9 formas nuevas generado. Los documentos históricos (`lotes_15_y_16.md`, `revision_semantica.md`) conservan las formas antiguas como registro.

## §137. Epopeya 12.8 «Pubu-fonu Kefe-nara» (pública), 2026-12-15

Epopeya de viaje y regreso en seis cantos, mezclando a los dioses del mundo de Owee. Por decisión del autor es **pública** y se lee en el sitio en glifos y en romano (sin audio). Solo usa nombres de persona hechos en Owee; la tabla que los relaciona con nombres reales sigue en el archivo local `Nombres_Owee_privado.md` (git-ignorado). Se quitó la línea de `.gitignore` de la versión privada. Idea del autor para después: un CLI que solo muestre y lea en glifos, e integrarlo en oweelinux.

## §138. Tres cánticos 12.9–12.11 con arpa, 2026-12-15

Tres textos nuevos de estilo épico-poético con la filosofía de Owee: 12.9 «Faro-naku re Lare-naku» (dos hijos no de sangre de un dios viejo que no puede tocarlos; cada uno sigue su camino; «la desgracia de vivir» como mitad de la vida), 12.10 «Mapegu re taro-go» (un mono que quiere ser dios, encerrado bajo la montaña y liberado por el agradecimiento, no por la fuerza), 12.11 «Sura-sone re Duma-sena» (el pastor de la flauta al que se llama «dios»; actuar sin desear el fruto). Solo vocabulario existente. Audio: narración (velocidad 1,12) con arpa ambiental sintetizada (Karplus-Strong, escala pentatónica) mezclada por `Pronunciacion/herramientas/arpa_ambiente.py` (numpy + ffmpeg, sin dependencias nuevas). Frases marcadas para oído humano: 22/44, 44/51 y 17/43.

## §139. Lote 43: servidores, web y nube, móviles, 2026-12-15

41 compuestos nuevos (VERIFICADAS hasta aprobación del autor): servidores (se-bema-meka balanceador de carga, kare-no-mena registro de errores, daro-raga orquestación, mora-fese alta disponibilidad, bosa-pe-fena recuperación ante desastres, kare-mede-gora entorno de pruebas, daro-kelo tarea periódica, meka-kefe-nara administrador de sistemas, tera-dare-se copia programada, remu-kopa imagen de contenedor, tera-daro-no tiempo de inactividad, fadu-sena certificado de seguridad, choma-doke centro de datos, tare-meka máquina física, meka-pema-foma configuración del servidor, galo-te-dore estado del servicio, galo-pado/galo-gune iniciar/detener servicio), web (kade-tera-pado/-gune inicio/cierre de sesión, pema-lorudu botón de enviar, rela-mado aplicación web, kume-loka comercio electrónico, mena-sena cookie, kore-rela-bosa enlace roto, gura-sape-po carga lenta, kera-seta resultados de búsqueda, pado-lodu-tabe página de inicio, gade-remu avatar), datos (nado-feke-gade clave primaria) y móviles (pegu-mado aplicación móvil, mado-nado-pode permisos, dema-no-mode no molestar, pegu-fedo-kema tarjeta SIM, pado-loke-tabe pantalla de inicio, enu-gura-sape carga rápida, pado-lorudu/enu-lorudu botones de inicio/encendido, shuse-pase-no llamada perdida, shuse-duma-bo llamada entrante, sena-pema-kore cobertura). Cobertura de informática 46 % → 50 % (servidores 20→66 %, web 29→50 %, móviles 23→50 %). Interfaz real: 80,3 %. Audio generado.

## §140. Lote 44: mensajes, hardware y aplicaciones, 2026-12-15

14 compuestos nuevos (VERIFICADAS): nado-tare-no no disponible, fena-kade aplicar, kelo-pode-dare reintentar, pado-telo-moke requiere reiniciar, kera-seta-nuse sin resultados, meka-nado puerto/conector, remu-fedo-kema tarjeta gráfica, sone-fedo-kema tarjeta de sonido, enu-pado-kore fuente de poder, fedo-kema-lodu lector de tarjetas, doke-gura-meka / doke-pema-meka dispositivo de entrada/salida, sade... (calendario ya existía como fusu-seta), remu-telo-mado editor de fotos. Once propuestas ya existían con otra forma (escáner, proyector, enchufe, sensor, circuito, huella, calendario, contactos, linterna, videollamada, alarma) y se descartaron. Informática 50 % → 51 %.

## §141. Guía de frases de interfaz, 2026-12-15

Nueva guía `08_Integracion/Guia_Frases_Interfaz.md` y datos `08_Integracion/datos/ui_frases.tsv` (99 mensajes y botones en Owee: confirmaciones, errores, estados, avisos, ajustes, cuenta, mensajes, sistema, tiempo, cortesía), con reglas de armado (SOV, `no` tras el verbo, `ka` al final, una sola marca `pe`/`te`/`pu`, `gune-pe` = hecho). Validador `08_Integracion/herramientas/validar_frases.py` (añadido a `verificar_todo.py`): toda palabra existe completa en el léxico; sin compuestos inventados. Las frases usan solo palabras ya aprobadas o de los lotes 41-44.

## §142. Revisión de frases de interfaz 0.2 y lote 45 (ciencias), 2026-12-15

Por indicación del autor, las frases de interfaz se revisaron para que no cambien de sentido sin contexto: solo se usan palabras cuya glosa contiene el sentido usado (Anterior = pe-duma, Salir = duma-ba, Cargando = doke gura te, «No se pudo X» = X pode no, Batería baja = enu po); se retiró «Bienvenida» (falta palabra). Lote 45 (33 VERIFICADAS): biología (bora-dare-gume proteína, telo-dare-gume enzima, suma-reka-gume hormona, nelo-sura-gume polen, pade-doke herencia genética, suma-doke-telo mutación, delo-ruma depredador, saku-duma-ruma presa), geografía (suna-lobe-taro golfo, suna-duma-gu cascada, suna-duma-gune delta, taro-se llanura, taro-go-se meseta, taro-suna-gune cabo, gora-doma-loka ecuador, gora-gune polo, suna-pado-kore manantial, suna-mude-kore pantano), historia (lu-bade-saro colonia, rena-se-beka tratado, kore-delo-faro conquista, tame-luma-kera descubrimiento, tame-kema-dare invención, saro-lare-pa civilización, bade-pa-nara emperador, bade-mela dinastía, gule-tera antigüedad, kuma-bosa-gule ruina) y ciencias de la tierra (taro-delo erosión, taro-gu-dure sedimento, gule-suma-taro fósil, mune-suna-kelo marea, sura-faro-kelo huracán). Audio generado.

## §143. Lote 46: medicina, arte, economía y filosofía, 2026-12-15

15 compuestos nuevos (VERIFICADAS): bora-sule-feke anestesia, bora-bosa-sena cicatriz, sado-feke-luda jarabe, bora-salo-remu radiografía, sado-bosa-saro epidemia, sado-bosa-duma contagio, bora-gase-dare higiene, fame-sado nutrición, sado-gume vitamina, nara-remu retrato, lena-sone-seta acorde, kume-bado-pa inflación, foma-kuma tribunal, rena-kare lógica, nume-faro voluntad. Glosas ampliadas en formas ya existentes: doma-kelo «latido / pulso», sado-foma «tratamiento / terapia». Cobertura de ciencias: física y química, sin huecos; medicina, arte, economía y filosofía casi completas (quedan antibiótico, asma, trama, danza como forma propia).

## §144. Lote 47 y expresiones del mundo (§13 de la Literatura), 2026-12-15

44 compuestos nuevos (VERIFICADAS) para deporte (lena-duma-nara jugador, faro-lena competir, faro-lena-seta torneo, faro-lena-kore estadio, bora-tase entrenar, lurufa-sena medalla, lurufa-no derrota, lurufa-se empate), caza (ruma-delo-nara cazador, ruma-delo-feke trampa, ruma-suna-delo pescar, kalu-sena rastro, ruma-seta manada, paku-luma acechar, fadu-kuma refugio), guerra (naro-bade capitán, reme-no-nara enemigo, reme-naro aliado, bora-fadu-lobe armadura, fadu-kuma-pa fortaleza, fadu-kado muralla, faro-tada-pado atacar, naro-malo-tera tregua, lurufa-pema rendirse, saku-nara cobarde, saku-no valiente, sura-sone-pa trompeta), ritual (pu-reka profecía, pu-reka-nara oráculo, pase-pema sacrificio, noke-pema-tabe altar, fonu-dare ritual, fonu-lena-reka bendición, bosa-reka maldición, tare-pelo-reka juramento, fonu-sabe-sone himno, fonu-kema-reka plegaria, fonu-pubu peregrinación, suma-gune-fonu funeral, gule-pade ancestro) y expresiones (reme-gura bienvenida, lena-nobe-reka brindis, doma-bosa-reka pésame, gule-reka refrán). Nueva sección §13 «Expresiones del mundo de Owee» en la Literatura: saludos, brindis y pésame, juramento/bendición/maldición, plegarias, caza, deporte, guerra, proverbios mayores y epítetos. La maldición no desea la muerte: desea que se debilite el fuego (la ambición).

## §145. Lote 48 y expresiones de la vida diaria (§14 de la Literatura), 2026-12-15

34 compuestos nuevos (VERIFICADAS) de amor, familia, emociones, humor, trabajo y vida diaria: gusha-rela matrimonio, lore-kera-nume cortejar, lore-pado enamorarse, nume-pase envidia, gusha-rela-gune divorcio, gusha-suma-gune viudo, rela-dure fidelidad, nofo-tera infancia, nara-tame-tera juventud, gule-nara-tera vejez, pade-pase-no huérfano, naku-gura adoptar, naku-kefe-lore crianza, fada-pa ira, dune-nuse aburrimiento, pu-dune-saku ansiedad, lare-nume curiosidad, gura-lena-dune gratitud, pelo-bosa-dune culpa, tare-no-lena broma, bosa-sabe burla, sabe-lena-pa carcajada, du-reka-fada discutir, reka-fadu-no rumor, fada-reka insulto, lafe-pa-reka elogio, bosa-rude-reka disculparse, daro-gune jubilación, naro-daro-no huelga, daro-mena-beka currículum, go-duma ascenso, daro-ba despido, fusu-sule-po siesta, kuma-nara anfitrión. Glosas ampliadas: sape-moke «emergencia / prisa», kuma-telo «mudarse / mudanza». Nueva sección §14 de la Literatura con siete bloques de expresiones (cortejo, enfado, humor, trabajo y comercio, nacimiento, casamiento, vejez y despedida).

## §146. Aprobaciones de los lotes 43-48 y Reme, guía de estudio, 2026-12-15

El autor aprobó desde la página de revisión todas las palabras de los lotes 41 a 48 (APROBADA: 2009; VERIFICADA: 0). Nueva página del sitio `reme.html` (`07_Sitio_Web/reme.js`): **Reme** («amistad») es una guía de estudio **sin IA, sin red y sin servicios externos**, que funciona solo con reglas: pregunta meta (aprender desde cero, leer, buscar palabra, escribir en glifos, ciencias, usar Owee en el equipo), nivel y tiempo y lleva a la página adecuada, con una frase de ánimo en Owee (p. ej. `mene duma! tu pode! tu faro-pa! tu lurufa! tare, tare, tare!`) validada contra el léxico. Pendiente: «qué hay de nuevo» al actualizar, buscador y versión CLI/oweelinux. Por la regla de que nada de Claude/IA aparezca en lo visible del proyecto, el nombre técnico de la voz TTS se muestra como «es_MX (Piper, alta calidad)».

## §147. Reme: novedades y buscador, 2026-12-16

Reme (`reme.html`) incorpora **Novedades** (datos en `07_Sitio_Web/novedades.tsv`; recuerda en este navegador, con `localStorage`, la última versión vista y avisa si hay algo nuevo) y un **buscador** que filtra `assets/diccionario_owee.json` por español, inglés o forma Owee, con glifos y romano. Sigue sin IA, sin red externa y sin enviar datos. Probado en Chrome real (modo headless): rutas por meta/nivel/tiempo, frase de ánimo, búsqueda («agua»: 52 resultados, 8 mostrados), novedades y búsqueda sin resultados.

## §148. Reme, asistente flotante en todo el sitio, 2026-12-16

Por petición del autor (referencia: el widget «Meka» de su sitio personal), Reme pasa a ser un **asistente flotante** (botón «Pregunta a Reme», abajo a la derecha) en todas las páginas con cabecera. Responde preguntas sobre todo el contenido público: busca en un índice de 820 trozos de texto (gramática, curso, cuadernos, literatura, ciencias, informática, descargas; `assets/reme_indice.json`, generado por `build_site.py`) y en el diccionario (`diccionario_owee.json`), con glifos y romano, y enlaza a la página. Casos: «cómo se dice X» / «qué significa forma» → tarjetas del diccionario; saludo; ánimo (frases de ánimo en Owee); si no encuentra, sugiere términos. **No usa IA, ni servicios externos, ni envía las preguntas**: es recuperación local por palabras (puntuación tipo TF-IDF con prefijos, título y encabezado con más peso). Archivos: `07_Sitio_Web/reme_widget.js`, `build_reme_indice()` en `build_site.py`. Probado en Chrome real con 12 preguntas.

## §149. Reme: pestaña «Mis notas», 2026-12-16

El widget de Reme tiene dos pestañas: **Reme** (preguntas) y **Mis notas**. Las notas se escriben en romano o en glifos (botones Romano / Glifos; en modo glifos el texto se convierte a romano con `Owee.toRoman`), se guardan **siempre en romano** y solo en el navegador (`localStorage`, clave `reme-notas`), con varias notas, borrar y descargar `.txt`; una vista previa muestra la otra forma (glifos o romano). Probado en Chrome real: escribir en romano, ver los glifos, escribir con glifos y recuperar el romano, nueva nota, cambiar de pestaña.

## §150. CLI `owee` 0.1 (fases 1 y 2), 2026-12-16

Nueva carpeta `09_CLI/`: terminal en Owee sobre el bash real. Se teclea en romano y se ve en glifos al instante (`owee/editor.py`); las órdenes se escriben en orden SOV y se traducen a órdenes reales (`owee/ordenes.py`, 26 órdenes, todas con palabras del léxico); los nombres de archivo se guardan en romano y se muestran adaptados por el sonido; la salida se muestra en glifos con una traducción básica de errores (`owee/salida.py`). Subcomandos: `owee frase`, `owee roman`, `owee dic`. Pruebas en `09_CLI/tests`. Pendiente: fases 3 a 8 (salida con plantillas, editor tipo nano, red, ayuda, empaquetado, modo sin fuente). Para ver los glifos hace falta la fuente Owee instalada y elegida en la terminal.

## §151. Lotes 49, 50 y 51, 2026-12-28

Tres lotes aprobados por el autor (2134 palabras aprobadas): **49** negocio y proyectos (29, para poder describir un servicio de software); **50** religión (en tono descriptivo y neutral), India, comercio y ONG (52); **51** matemáticas, física, programación y enseñanza (44). Criterio del autor para religiones: no hay palabra distinta para «dios único» (se usa `fonu-kema` con `be-mora` solo dentro de lo que esa cultura cree) y «sacrificio» no tiene forma universal (ofrenda de animal `ruma-noke-pema`, entrega por amor `lore-pema`, renuncia `nume-nuse`, ofrenda `noke-pema`). Glosas ampliadas: `kare-mede` (validar), `telo-pode` (flexible), `daro-kuma` (taller / estudio), `fonu-kema-kuma` (templo / sinagoga), `tase-nara` (discípulo), `kore-fese` (frontera), `kado-pota` (vértice).

## §152. Guía de textos de enseñanza y modelos de textos, 2026-12-28

`03_Material_Ensenanza/Guia_Textos_de_Ensenanza_0.1.md`: modelos de enunciado, definición, teorema, demostración, solución, lectura de fórmulas, experimento y código. En la Literatura (0.5), nuevo **§15 Modelos de textos**: carta de presentación, invitación, ensayo, y artículos de ciencia, cultura (epopeya de la India), comercio (seda), humanitario y religión (descriptivo).
