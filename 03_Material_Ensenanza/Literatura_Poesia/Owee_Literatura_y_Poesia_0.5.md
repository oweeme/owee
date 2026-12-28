# Owee — Literatura y Poesía 0.5

**Estado:** borrador de trabajo. 0.2 añadió poemas de vida, filiales, de amor, de guerra y de filosofía; 0.3 añadió música y canciones (§8); 0.4 añadió mitos, dioses y cuentos (§9); 0.5 añade canto suave y romance (§8.8–8.9) con la herramienta `ritmo_cancion.py`.
**Línea editorial (decidida):** poesía de **pocas raíces muy cargadas**; el diccionario se amplía solo cuando un texto lo demuestra necesario.
**Base:** Registro maestro + Diccionario Base 1.0 (163 entradas). Todo texto Owee de este documento se
comprueba con `herramientas/validar_owee.py` (fonología V/CV, sin `i`, y que cada raíz exista en el léxico).

> **Regla de oro de este material:** los textos usan **solo vocabulario ya existente**. Lo que haría falta
> y no existe se lista en la sección 7 como *pendiente de decisión*; no se inventa en silencio
> (regla del Registro: las propuestas nuevas permanecen separadas hasta ser aceptadas).

---

## 1. Qué le da Owee a la poesía

Lo que ya define el idioma crea una poética propia sin añadir nada:

| Rasgo de Owee | Efecto poético |
|---|---|
| Solo sílabas V / CV, sin consonantes finales | Todo verso es una cadena limpia de sílabas abiertas; el ritmo se cuenta sin ambigüedad |
| Acento siempre en la 1.ª sílaba | Cada palabra de 2 sílabas es un pie *fuerte–débil*; un verso de 3 palabras tiene 3 golpes regulares |
| Solo 4 vocales (`a e o u`) | La rima por la vocal final es natural: `-a`, `-e`, `-o`, `-u` |
| Sin género, número ni conjugación | Los versos son densos y no obligan a precisar lo que el poeta quiere dejar abierto |
| Vocabulario conceptual (`suna` = agua, `salo` = luz…) | Imágenes elementales; cada raíz carga un campo, no un objeto concreto |
| Modificador **después** del concepto | Las imágenes se construyen concepto → matiz (`kuna-bore`, cielo + negro) |
| Escritura: 1 sílaba = 1 bloque | La métrica es **visible**: contar bloques es contar sílabas |

## 2. Reglas métricas propuestas

*(Convenciones de estilo literario, no de gramática. Pueden cambiarse sin tocar el idioma.)*

1. **Medida:** se cuenta en sílabas Owee (= bloques escritos). La vocal larga (`aa ee oo uu`) cuenta como una.
2. **Verso:** de 3 a 8 sílabas es la medida natural; versos de 4–6 son el estándar.
3. **Ritmo:** el acento cae en la primera sílaba de cada palabra; un verso de *n* palabras tiene *n* acentos.
4. **Rima:** por **vocal final** (asonancia). Rima plena opcional: misma sílaba final (`-ra`, `-ne`…).
5. **Pausa:** el verso termina donde termina la frase; el salto de línea hace de signo de pausa.
6. **Tiempo en relato:** el marcador (`pe`, `pu`) se pone **una vez** al abrir el relato; el contexto lo sostiene
   (aplicación de «no expresar dos veces lo ya expresado»).
7. **Puntuación:** aún no hay puntuación propia de Owee (pendiente en el Registro, §65). Aquí se usa `,` y `.`
   latinos, que el IME deja pasar.

## 3. Formas poéticas propuestas

Los nombres están en español; los nombres Owee son una **propuesta** (compuestos de raíces existentes) y
solo se vuelven estables si los aceptas.

| Forma | Descripción | Nombre Owee propuesto |
|---|---|---|
| **Dístico** | 2 versos | `soma-du` (idea-2) |
| **Cuarteto** | 4 versos, asonancia libre | `soma-fo` (idea-4) |
| **Poema-ciclo** | El último verso reenvía al primero | `kelo` (ciclo) |
| **Poema-cadena** | Cada verso empieza con la última palabra del anterior; encadena y cierra en círculo | `rela` (unión) |
| **Tríptico temporal** | Tres versos: pasado `pe` / presente `te` / futuro `pu` | `tera-ga` (tiempo-3) |
| **Dicho** | Una sentencia breve de 2–3 palabras | `soma` (idea) |

## 4. Poemas

### 4.1 Tera kelo — *El ciclo del tiempo* (poema-ciclo, 5 sílabas)

```owee
sade go duma
sade gu duma
mune go duma
mune gu duma
```

*sol arriba se mueve / sol abajo se mueve / luna arriba se mueve / luna abajo se mueve.*
Sube y baja el sol; sube y baja la luna. Al terminar, el verso 1 vuelve a empezar: el poema no acaba, **gira**.

### 4.2 Rela — *Unión* (poema-cadena, 4 sílabas)

```owee
suna salo
salo sura
sura sone
sone doma
doma lore
lore suma
suma suna
```

*agua, luz / luz, aire / aire, sonido / sonido, corazón / corazón, afecto / afecto, vida / vida, agua.*
Ocho conceptos del Núcleo inicial, cada uno atado al siguiente. El último (`suna`) es el primero: cierra el círculo.
Es también un ejercicio: lee cada par como «A con B».

### 4.3 Kuma — *Casa* (cuarteto, 6 sílabas)

```owee
me kuma bo mora
tu kuma bo mora
ne kuma bo malo
kuma lore mude
```

*yo en casa existo / tú en casa existes / el grupo en casa, en calma / casa de afecto lleno.*
Muestra: localización sin cópula (`kuma bo`), pronombres, y la construcción **concepto + modificador**
(`kuma` + `lore mude`, «casa [de afecto lleno]»).

### 4.4 Kuna-bore — *Noche* (cuarteto, 5-4-4-4)

```owee
kuna-bore bo
mune salo
nara sule
doma malo
```

*en la noche / luna, luz / la persona duerme / corazón, calma.*
Cuatro imágenes sin verbo: el cuadro lo completa el lector. `kuna-bore` (cielo + negro) es una **composición
poética**, no una palabra aprobada (ver §6).

### 4.5 Pe, te, pu — *Antes, ahora, después* (tríptico temporal, 4 sílabas)

```owee
me pe lare
me te karo
me pu tase
```

*yo antes supe / yo ahora entiendo / yo después aprenderé.*
Los tres marcadores temporales (`pe`, `te`, `pu`) en paralelo: el saber como camino en el tiempo.

### 4.6 Vida — *Kelo suma* (poema-ciclo)

```owee
suma-pado
nara tame
tera duma
nara gule
suma-gune
suma-pado
```

*nacimiento / persona nueva / el tiempo se mueve / persona vieja / muerte / nacimiento.*
`tame` (nuevo) y `gule` (viejo) son los dos extremos; el tiempo (`tera duma`) es lo único que se mueve entre ellos.
El último verso repite el primero: la vida es un ciclo (`kelo`).

### 4.7 Filial — *Pade naku* (progenitor y descendiente)

```owee
me pade pe suma pema
me pade pe fela
me pade pe galo
me naku pu pema
```

*mi progenitor me dio vida / me enseñó / me ayudó / mi descendiente dará.*
Lo recibido se vuelve lo que se da. Los verbos `pema` (dar) cierran y abren la cadena entre generaciones.
`pade` y `naku` son neutros: sirven para padre o madre, hijo o hija.

Segundo poema, el reverso (voz del progenitor):

```owee
me naku pe tame
me naku te gore-pa
me naku pu daro
me lore no fese
```

*mi descendiente fue nuevo / mi descendiente ahora es grande / mi descendiente trabajará / mi afecto no tiene límite.*

### 4.8 Amor — *Tu ko* (contigo)

```owee
tu ko, me kuna-salo
tu so, me kuna-bore
me doma tu bo
```

*contigo, mi día / sin ti, mi noche / mi corazón, en ti.*
El contraste nace solo de dos relaciones, `ko` (con) y `so` (sin). `kuna-salo` y `kuna-bore` son composiciones
(§6). El último verso no lleva verbo: el corazón *está en* ti (`bo`, interior).

### 4.9 Guerra y paz — *Naro balo naro* (grupo contra grupo)

```owee
naro balo naro
fada pore ko
taro bosa
kore nuse
suma-gune mude
sone nuse
```

*grupo contra grupo / enojo con fuego / la tierra se rompe / el lugar queda vacío / lleno de muerte / el sonido vacío.*
Seis versos sin una palabra de adorno: causa (`fada`), medio (`pore`), efecto (`bosa`, `nuse`), balance
(`mude` de muerte, `nuse` de sonido). Se cierra con silencio: `sone nuse`.

Poema de respuesta:

```owee
fada gune
malo pado
saro reme
tera duma
```

*el enojo termina / la calma comienza / comunidad, amistad / el tiempo se mueve.*
Un poema que mira al primero como un espejo: `gune` (fin) ↔ `pado` (comienzo).

### 4.10 Filosofía — *Rena* (pensar)

```owee
me rena, me mora
tera duma, me telo
me gade telo ka
tare ka-kore
```

*pienso, existo / el tiempo se mueve, yo cambio / ¿mi identidad cambia? / ¿dónde está la verdad?*
Cuatro versos con las tres raíces ontológicas (`mora`, `gade`, `tare`). Las dos preguntas usan `ka`
(sí/no) y `ka-kore` (dónde). Nota: la posición de interrogativos informativos aún es una decisión pendiente
del Registro (§7): aquí aparece sola al final del verso, que es la lectura más segura.

Dichos filosóficos:

```owee
nara gora palo
pado gune, gune pado
rela suma
mora gade ko
```

*la persona es parte del mundo / el comienzo es fin, el fin es comienzo / la unión es vida / la existencia, con identidad.*

## 5. Prosa y otros textos

### 5.1 Relato breve — *Nara ko suna* (La persona y el agua)

El marcador `pe` se pone una sola vez; el resto del relato queda en pasado por contexto.

```owee
nara pe duma
nara suna nume
suna lu
nara sape-po duma
suna kera
nobe pume
nara malo
```

| Owee | Español |
|---|---|
| nara pe duma | Una persona se puso en marcha. |
| nara suna nume | Deseaba agua. |
| suna lu | El agua estaba lejos. |
| nara sape-po duma | Caminó despacio. |
| suna kera | Consiguió agua. |
| nobe pume | Bebió. |
| nara malo | Quedó en calma. |

*Estructura:* partida → deseo → obstáculo → esfuerzo → logro → calma. Es el molde del cuento mínimo en Owee.

### 5.2 Dichos (proverbios)

```owee
suma duma
reme faro-pa
ke tu galo, ne galo
lare no fese
tera telo, tare no telo
```

| Owee | Español |
|---|---|
| suma duma | La vida es movimiento. |
| reme faro-pa | La amistad es fuerte. |
| ke tu galo, ne galo | Si tú ayudas, el grupo ayuda. |
| lare no fese | El saber no tiene límite. |
| tera telo, tare no telo | El tiempo cambia; la verdad no cambia. |

### 5.3 Diálogo mínimo (para teatro y práctica oral)

```owee
tu sado ka
me sado, me malo
tu ka
```

*¿Estás bien? — Estoy bien, estoy en calma. — ¿Y tú?*

## 6. Composiciones poéticas sugeridas (NO son léxico)

Combinaciones **concepto + modificador** con raíces existentes, útiles como imágenes. Se escriben con guion,
como las derivaciones del diccionario, pero **no** se añaden al léxico mientras no las apruebes.

| Composición | Construcción | Imagen |
|---|---|---|
| `kuna-suna` | cielo + agua | lluvia |
| `kuna-bore` | cielo + negro | noche |
| `mune-salo` | luna + luz | luz de luna |
| `suma-pado` | vida + comienzo | nacimiento |
| `suma-gune` | vida + fin | muerte |
| `doma-duma` | corazón + movimiento | emoción, latido |
| `dune-lena` | sentir + agrado | alegría (forma establecida en el Primer Diccionario) |

## 7. Lo que falta para una literatura más rica (decisiones tuyas)

Conceptos que la poesía pedirá pronto y que **no existen** en el léxico actual. Para cada uno conviene decidir
si se **compone** (barato, sin tocar el vocabulario) o se **crea una raíz nueva** (cuesta; hay que revisar colisiones).

| Concepto | ¿Componer? | Nota |
|---|---|---|
| noche / día | `kuna-bore` / `kuna-salo` | Parece que una composición basta |
| mar, río, lago | `suna` + modificador de tamaño/lugar | p. ej. `suna gore-pa` |
| montaña | `taro gore-pa` o `taro go` | Requiere decisión |
| viento | `sura duma` | Natural |
| estrella | `kuna salo` | Natural |
| flor, árbol | `nelo` + modificador | Probable raíz propia si se usa mucho |
| canto, palabra, nombre | `sone`, `reka`, `sena` + modificador | `sone lena` = sonido agradable |
| bello / triste | `lafe-pa` / `dune-po` | `lafe` es aún PROVISIONAL |
| amor | `lore` | Ya existe (afecto) |
| sueño (dormir/soñar) | `sule` + `soma` | Distinguir dormir de soñar |
| verbos «decir», «cantar», «caminar» | — | No hay verbo dedicado: hoy `reka`, `sone`, `duma` cargan ese sentido por contexto |

**Decisión tomada:** poesía de pocas raíces muy cargadas, y construir el diccionario con rigor por debajo
(sitio web: sección *Diccionario*, con campos, uso en textos y raíces sin usar). Ampliar solo lo que los textos
demuestren necesario.

## 8. Música y canciones

Owee es una lengua muy **cantable** por construcción. Esta sección fija una prosodia musical propuesta y presenta las primeras canciones.

### 8.1 Por qué Owee canta bien

| Rasgo | Consecuencia musical |
|---|---|
| Todas las sílabas son abiertas (V/CV) | Cualquier sílaba admite una nota larga: no hay consonantes finales que cortar |
| Solo 4 vocales (`a e o u`) | Vocales puras y estables; `a` y `o` son las más abiertas para notas sostenidas, `u` para notas graves |
| Acento siempre en la 1.ª sílaba | La **primera sílaba de cada palabra cae en tiempo fuerte**: sin conflicto entre acento y compás |
| Sin `i` ni consonantes finales | No hay diptongos ni cierres: el canto fluye |
| Sin conjugación | Se puede cambiar de lugar o repetir una palabra sin romper la gramática |

### 8.2 Prosodia musical propuesta

1. **Una palabra de 2 sílabas = un pulso** (dos corcheas: fuerte–débil).
2. **Los monosílabos son átonos** (`me`, `tu`, `bo`, `ko`, `pe`…): forman anacrusa y se apoyan en la palabra siguiente.
3. **Compás por número de pulsos del verso:** 2 palabras → 2/4 (o 4/4 lento, dos tiempos por palabra) · 3 palabras → 3/4 (o 6/8) · 4 palabras → 4/4. Un verso solo de monosílabos (`tu ko`) lleva un pulso por palabra.
4. **Rima:** asonancia por vocal final; en estribillos, rima plena (misma sílaba final).
5. **Repetición:** una palabra repetida (`sule, sule`) es un recurso normal; no cambia la gramática.
6. **Canon:** cualquier poema-ciclo (`kelo`) es un canon natural: el §4.1 *Tera kelo* se canta a 4 voces, cada una entrando un verso más tarde.

La herramienta `herramientas/prosodia.py` calcula pulsos y compás de cada verso (la `▲` marca el tiempo fuerte; el `·` un átono):

```text
python3 herramientas/prosodia.py Owee_Literatura_y_Poesia_0.5.md -s Sule
```

### 8.3 Sule — *Canción de cuna* (2/4, lento, ♩ = 60)

Forma: A (estrofa) · B (estribillo) · A · B.

```owee
naku sule
mune salo
kuna malo
me lore mora
```

*hijo, duerme / la luna, luz / el cielo, calma / mi afecto está.*

Estribillo (se repite):

```owee
sule sule
kuma bo, kuma bo
fadu mora
```

*duerme, duerme / en casa, en casa / la seguridad existe.*

### 8.4 Doma bo — *Canción de amor* (4/4, balada lenta, ♩ = 72)

> Cántala en **estilo romance** (§8.8): acento por duración y altura, legato. En estilo marcha suena a grito.

Forma: A · A · B (estribillo) · A · B.

```owee
tu ko, me kuna-salo
tu so, me kuna-bore
tera duma
doma no duma
```

*contigo, mi día / sin ti, mi noche / el tiempo se mueve / el corazón no se mueve.*

Estribillo:

```owee
tu ko, tu ko
me doma lena
tu ko, tu ko
me suma salo
```

*contigo, contigo / mi corazón, agrado / contigo, contigo / mi vida, luz.*

### 8.5 Naro duma — *Canción de comunidad y trabajo* (2/4, marcha, ♩ = 112)

Forma: estrofa solista · estribillo coral (todos).

```owee
ke tu galo, ne galo
saro faro-pa
daro kefe
fadu mora
```

*si tú ayudas, el grupo ayuda / la comunidad es fuerte / el trabajo sostiene / la seguridad existe.*

Estribillo coral:

```owee
naro duma
daro galo
reme faro-pa
saro fadu
```

*el grupo se mueve / el trabajo ayuda / la amistad es fuerte / la comunidad, seguridad.*

### 8.6 Tera kelo — *Canon a 4 voces*

Letra del §4.1 (sin cambios), 2/4 o 3/4 lento. Cada voz canta el poema entero; la voz 2 entra cuando la 1 llega al segundo verso, etc. Como el último verso enlaza con el primero, el canon **no tiene final natural**: se detiene cuando el director decide.

### 8.7 Cómo escribir una canción nueva

1. Elige el **compás** y cuenta palabras por verso (2, 3 o 4).
2. Escribe el verso en el `.md` dentro de un bloque `owee`.
3. Valida: `validar_owee.py` (vocabulario y fonología).
4. Analiza: `prosodia.py` (pulsos y compás).
5. Pon la melodía: la primera sílaba de cada palabra de 2+ sílabas va en tiempo fuerte.

### 8.8 Cantar con suavidad: el acento sin gritar

**El problema.** En Owee el acento cae **siempre en la primera sílaba** de cada palabra. Si cada acento se canta *fuerte y seco* sobre el tiempo fuerte, suena a **marcha o a grito**: perfecto para un himno, pero no para un romance. **No hace falta tocar la raíz de los acentos.** El acento sigue donde está; lo que se elige es **cómo se realiza al cantar**.

**Idea clave:** un acento puede marcarse con cuatro cosas distintas. La marcha lo hace con *intensidad*; el romance lo hace con *duración* y *altura*:

| Dimensión del acento | Marcha / grito | Romance | Canción de cuna |
|---|---|---|---|
| Intensidad (volumen) | fuerte (f–ff) | casi pareja (p–mp) | muy suave (pp) |
| Duración | corta | **la sílaba acentuada dura el doble** | larga, tres veces |
| Altura | plana (tónica/quinta) | **un grado más aguda** | rango estrecho |
| Articulación | staccato | **legato** (las notas se unen) | legato muy ligado |
| Tempo | 112 BPM | 54–72 BPM | ~54 BPM |
| Final de verso | corto | **largo (2 tiempos)** y vuelve a la nota base | muy largo |

**Recetas para un romance**

1. **Acento = nota larga o más aguda, no más fuerte.** Dinámica pareja y **legato**: así el acento se *oye* sin golpear.
2. **Aprovecha que todo es sílaba abierta.** No hay consonante final que corte: las palabras se ligan solas. Canta en **frases largas** y respira tras 2 o 3 palabras.
3. **Rompe el vaivén de marcha.** Muchas palabras de dos sílabas seguidas dan «fuerte-débil, fuerte-débil»; mézclalas con **monosílabos de anacrusa** (`me`, `tu`, `bo`, `ko`) y con **compuestos largos** (`kuna-bore`, `sade-kelo`), que hacen arcos más amplios.
4. **Melismas con vocales largas.** Owee ya permite alargar las vocales (`aa ee oo uu`): escribe `suuna` o `lenaa` y canta varias notas sobre esa vocal. La sílaba acentuada **sigue siendo la misma**.
5. **Paleta de consonantes suaves.** Las consonantes `m n l r s f sh` (sonantes y fricativas) suenan envolventes; `p t k b d g ch` (oclusivas) suenan secas. Para un romance, elige palabras de la paleta suave:
   - **Suaves (41 del léxico base):** `mene` · `rane` · `nara` · `suma` · `rela` · `faro` · `salo` · `suna` · `sura` · `fure` · `lare` · `rena` · `sone` · `luma` · `nume` · `mora` · `nelo` · `ruma` · `mune` · `sule` · `mena` · `soma` · `lena` · `malo` · `lore` · `fena` · `naro` · `mela` · `reme` · `sare` · `saro` · `foma` · `fame` · `lafe` · `nuse` · `fese` · `rale` · `fale` · `fela` · `sena` · `mase`
   - **Fuertes (19):** `gade` · `pode` · `paku` · `kade` · `pade` · `bade` · `pado` · `kopa` · `tabe` · `dabo` · `doke` · `beka` · `bado` · `tada` · `gabu` · `dapa` · `dopo` · `kebu` · `doto`
6. **Rima y final en vocales abiertas.** Termina el verso en `a` u `o` para sostener la nota; la `u` da intimidad. Cierra siempre en la **nota base**.
7. **Compás.** 3/4 lento o 6/8 de balada; 54 a 72 BPM.
8. **Permitido:** que la sílaba acentuada vaya en un tiempo débil, sincopada, **siempre que siga siendo la más prominente de su palabra** por duración o altura. **Prohibido:** mover el acento a otra sílaba (eso sí rompería la raíz).

**Herramienta.** `herramientas/ritmo_cancion.py` convierte una letra en un boceto (MIDI, WAV y ABC) según el estilo, para *oír la diferencia* sin cantante:

```text
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Doma bo" --estilo romance -o audio
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Doma bo" --estilo marcha  -o audio
```

La misma letra de *Doma bo* suena a balada con `romance` y a grito con `marcha`. Son bocetos de ritmo y acento (sin voz); los archivos de demostración están en `audio/`.

### 8.9 Mune lore — *Canción de romance* (paleta suave, 3/4 lento)

Toda la letra usa **consonantes suaves** y vocales abiertas; solo `tu` aporta una oclusiva.

```owee
mune salo mora
suna sone lena
me lore, tu nume
lena, lena, malo
```

*la luna, luz, existe / el agua, sonido, agrado / mi afecto, tu deseo / agrado, agrado, calma.*

Estribillo (se repite):

```owee
tu me suma
me tu lore
mune, mune, salo
```

*tú eres mi vida / yo te quiero (yo, a ti, afecto) / luna, luna, luz.*

Para cantarla: tempo 60, estilo `romance`, estribillo con la vocal final de `salo` alargada (`saloo`). Pronúnciala siguiendo la guía de pronunciación.

### 8.10 Mune kuma — *Canción de cuna de cuento de hadas* (6/8, ♩ = 58)

Un cuento cantado para dormir. Estructura: **apertura** (`pado`, «al principio») → **cuento** → **estribillo de arrullo**. Lleva el **vocativo** (`naku, sule`) y usa casi solo consonantes suaves.

**Estrofa 1 — el cuento de la luna**

```owee
pado, mune pe mora
mune kuma kuna bo
mune naku, sade-lu
sade-lu salo lena
```

*al principio, la luna existía / la casa de la luna, en el cielo / los hijos de la luna, las estrellas / las estrellas, luz agradable.*

**Estrofa 2 — el pájaro del sueño**

```owee
kuna-bore, ruma-kuna duma
ruma-kuna sule pema
naku sule
mune malo
```

*en la noche, el pájaro se mueve / el pájaro da sueño / el niño duerme / la luna, calma.*

**Estribillo (se repite al final de cada estrofa)**

```owee
naku, sule, sule
mune lore
kuma bo, kuma bo
fadu mora
```

*hijo, duerme, duerme / la luna te quiere (afecto) / en casa, en casa / la seguridad existe.*

**Cómo está pensada**
- **Compás 6/8 y paso de balanceo**: cada palabra de dos sílabas es una «mecida» (larga–corta); el acento sigue en la primera sílaba.
- **Escala mayor pentatónica** (re–mi–fa♯–la–si) y **acompañamiento de caja de música** (acordes D – Bm – G – A): suena a cuento sin resultar infantil.
- **Frases A – A′ – B – A**: la tercera frase repite el motivo de la primera una nota más arriba; la última cierra en la tónica.
- **Paleta suave**: `mune`, `salo`, `lena`, `malo`, `lore`, `suma`, `kuma`. El vocativo `naku,` inicia el estribillo.

**Hazla tuya (melodía propia o automática)**

```text
# 1) Boceto automático con melodía elaborada y acompañamiento
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Mune kuma" --estilo hadas -o audio
# 2) Solo el ritmo (una nota por sílaba) para que compongas tú la melodía
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Mune kuma" --estilo hadas --melodia ritmo -o audio
# 3) Tu propia melodía: genera la plantilla, rellena las notas y vuelve a ejecutar
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Mune kuma" --estilo hadas --plantilla -o audio
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Mune kuma" --estilo hadas --melodia audio/mune_kuma_melodia.txt -o audio
```

### 8.11 Mena bo — *Balada de nostalgia* (4/4, ♩ = 76, do♯ menor)

Canción **original** escrita en Owee con el ánimo de una balada de añoranza y la forma clásica: **estrofa – coro – solo – estrofa – coro – puente – coro final**. Usa la armonía de la balada (C#m, B, A, E, G#m, F#m) que me pasaste como **plantilla de acordes**; la letra es nueva. Las líneas que empiezan con `#` son **directivas** para la herramienta (tonalidad y acordes) y no forman parte de la letra.

**Estrofa 1** (acordes C#m B A E)

```owee
# tono: C#m
# acordes: C#m B A E
kuna-bore, me mena bo tu mora
tera pe duma, me nume no duma
tu kore lu, me doma tu bo
me suma tu so, fure-po
# acordes: C#m G#m A E B
me pe bosa, me lare
tu pe nume rude, me no pe karo
tera lu, kuna-bore le
me nume: tu ko pu-kelo
```

*en la noche, en mi memoria tú existes / el tiempo pasó, mi deseo no pasa / tu lugar está lejos, mi corazón en ti / mi vida sin ti, fría // yo rompí, lo sé / tú querías reparar, yo no entendí / el tiempo lejos, la noche cerca / quiero: contigo, otra vez.*

**Coro** (acordes F#m B G#m C#m A B E)

```owee
# acordes: F#m B G#m C#m A B E
tu ka-kore mora
me kuna-bore bo, tu sone
tu le, me fure-pa
tu lu, me fure-po
de pado, tu me lore
tu ka-kore mora
tu ka-kore mora
```

*¿dónde estás? / en mi noche, tu voz / tú cerca, yo cálido / tú lejos, yo frío / desde el comienzo, tú eres mi afecto / ¿dónde estás? / ¿dónde estás?*

**Solo** (instrumental, sobre la armonía de la estrofa)

**Estrofa 2** (acordes C#m B A E)

```owee
# acordes: C#m B A E
me kalu-duma, kuna-bore bo
sade-lu salo, mune malo
me tu nume, me tu pu kera
ke tu nume, tera bure
```

*camino en la noche / las estrellas brillan, la luna en calma / te deseo, te encontraré / si tú quieres, el tiempo se abre.*

**Puente** (acordes A B A B E)

```owee
# acordes: A B A B E
kuna-bore mude
sone nuse
me kuma nuse
ke tu pu duma, kuma mude
tu ka-kore mora
```

*la noche llena / el sonido vacío / mi casa vacía / si tú vienes, la casa se llena / ¿dónde estás?*

**Cómo está construida**
- **Nostalgia con la gramática de Owee:** `me nume no duma` («mi deseo no pasa») usa la negación `no` junto al verbo; `tu so` («sin ti») usa `so`; el paralelo `tu le, me fure-pa` / `tu lu, me fure-po` convierte cerca y lejos en calor y frío.
- **Vocativo y pregunta:** `tu ka-kore mora` («¿dónde estás?») es el gancho del coro: el interrogativo ocupa el lugar de lo preguntado, sin `ka` al final.
- **Estilo de canto:** `balada` (romance a 76 BPM): el acento por **duración y altura**, no por volumen, para que el coro emocione sin gritar.
- **Acordes:** la herramienta los reparte verso a verso y los usa para el acompañamiento y para la hoja ABC.

```text
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Mena bo" --estilo balada -o audio
python3 herramientas/ritmo_cancion.py Owee_Literatura_y_Poesia_0.5.md -s "Mena bo" --estilo balada --melodia ritmo -o audio
```

## 9. Mitos, dioses y cuentos

### 9.1 Nombrar a los dioses

Una **deidad** es un *ser sagrado* (`fonu-kema`; nunca es una persona). Los dioses **elementales** se nombran con su elemento + `fonu-kema`: así el panteón sale de las raíces que ya existen y no hace falta inventar nombres propios.

| Deidad | Owee | Construcción |
|---|---|---|
| deidad (en general) | `fonu-kema` | sagrado + ser |
| del fuego | `pore-fonu-kema` | fuego + sagrado + ser |
| del agua | `suna-fonu-kema` | agua + sagrado + ser |
| de la tierra | `taro-fonu-kema` | tierra + sagrado + ser |
| del aire | `sura-fonu-kema` | aire + sagrado + ser |
| de la vida | `suma-fonu-kema` | vida + sagrado + ser |
| del sol / de la luna | `sade-fonu-kema` / `mune-fonu-kema` | sol/luna + sagrado + ser |
| de la muerte | `gune-fonu-kema` | fin + sagrado + ser |

### 9.2 Gora pado — *El comienzo del mundo* (mito de creación)

```owee
pado
gora nuse
salo no
sone no
fonu-kema pe mora
fonu-kema pe reka
salo pe mora
sade pe mora
mune pe mora
taro-fonu-kema pe suna dare
suna-fonu-kema pe suma dare
suma pe duma
nara pe mora
gora lena
```

*al principio / el mundo, vacío / ni luz / ni sonido / la deidad del cielo existió / la deidad del cielo habló / la luz existió / el sol existió / la luna existió / la deidad de la tierra hizo el agua / la deidad del agua hizo la vida / la vida se movió / la persona existió / el mundo, agrado.*

Estructura: **vacío** (`nuse`) → **palabra** (`reka`) → **luz** → **astros** → **agua** → **vida** → **persona**. Sin una sola palabra nueva.

### 9.3 Sade re mune — *El sol y la luna* (mito sobre los eclipses)

```owee
sade re mune pe reme
sade go duma
mune gu duma
sade re mune lu pe mora
sade mune tada pe nume
mune pe reka
kelo, tu me pu tada
ke kelo gune, sade-kose
```

*el sol y la luna fueron amigos / el sol sube / la luna baja / el sol y la luna estaban lejos / el sol deseó tocar a la luna / la luna habló: «en el ciclo, tú me tocarás» / cuando el ciclo termine, eclipse.*

### 9.4 Ruma-kuna re ruma-suna — *El pájaro y el pez* (fábula)

```owee
ruma-kuna pe duma
ruma-kuna suna nume
suna lu
ruma-kuna pe reka
«suna ka-kore»
ruma-suna pe reka
«suna kore-le mora»
ruma-kuna pe nobe pume
ruma-kuna lena
ke tu galo, ne galo
```

*el pájaro se movió / el pájaro deseaba agua / el agua estaba lejos / el pájaro habló: «¿dónde está el agua?» / el pez habló: «el agua existe aquí» / el pájaro bebió / el pájaro, agrado / si tú ayudas, el grupo ayuda.*

### 9.5 Convenciones narrativas

1. **Apertura:** `pado` («al principio») abre el relato; **cierre:** `gune` («fin») lo termina.
2. **Tiempo:** `pe` **una sola vez** en la primera oración; el resto queda en pasado por contexto.
3. **Diálogo:** el verbo `reka` presenta al que habla y su discurso va **entre « »** en la línea siguiente.
4. **Personajes:** sin nombres propios, se nombran por su **función** o su **elemento** (`ruma-kuna`, `sade-fonu-kema`), con el vocativo propuesto en la Gramática 1.1 si se les habla.
5. **Moraleja:** una línea final en forma de **dicho** (§5.2), separada del relato.

## 10. Siguientes pasos sugeridos

1. Que revises los poemas (§4) y el relato y me digas cuáles suenan *a Owee* y cuáles no.
2. Decidir las composiciones de la §6 (aprobar / rechazar).
3. Resolver los pendientes del Registro que afectan al texto largo: posición de interrogativos y puntuación.
4. Escribir 10–20 textos más breves (dichos, cuartetos) y **de ahí** extraer qué vocabulario falta.
5. ✓ PDF imprimible con Owee Sans: `Owee_Literatura_y_Poesia_0.5.pdf` (se genera desde el sitio web).

## 11. El libro de los ciclos — historias y sentencias del universo, las plantas y la vida

*Autoría original (borrador, 2026-10-22).* Textos de **referencia filosófica** escritos al modo de los libros de sabiduría taoístas: frases breves, paradoja, y las imágenes del **agua, el vacío, el valle, la raíz y el ciclo**. No copian ni parafrasean ningún libro: usan las mismas herramientas (contraste, comparación, silencio) con las raíces de Owee. Son tres historias (§11.1–11.3) y tres grupos de sentencias: el **universo** (`gora`), las **plantas** (`nelo`) y la **vida** (`suma`).

**Reglas de este apartado:** solo vocabulario ya existente (se comprueba con `validar_owee.py`); orden SOV; modificador después del concepto; sin cópula (`kuna gore-pa-pa` = el cielo es muy grande); `pe` una sola vez al abrir un relato; moraleja final como dicho. Los relatos usan las convenciones de §9.5.

### 11.1 Gora kelo — *El universo que respira* (historia)

```owee
pado
gora pe sura gura
gora sura pema
gora gore-pa
gora gore-po
kelo
nuse bo, gora mora
gora bo, nuse mora
kelo no gune
```

*al principio / el mundo recibió aire / el mundo dio aire / el mundo, grande / el mundo, pequeño / ciclo / en el vacío, el mundo existe / en el mundo, el vacío existe / el ciclo no termina.*

Idea: el universo no se crea una vez; **respira** (recibe y da, crece y se encoge) y lo lleno y lo vacío se contienen mutuamente.

### 11.2 Suna re taro-goda — *El agua y la piedra* (fábula)

```owee
suna re taro-goda pe reme
taro-goda faro-pa
suna faro-po
taro-goda pe reka
«tu faro-po»
suna pe reka
«me gu duma»
taro-goda no duma
suna duma
kelo pe duma
taro-goda gore-po
suna gore-pa
faro-po, dure-pa
```

*el agua y la piedra fueron amigas / la piedra, fuerte / el agua, débil / la piedra habló: «tú eres débil» / el agua habló: «yo bajo» / la piedra no se movió / el agua se movió / los ciclos pasaron / la piedra, pequeña / el agua, grande / lo débil dura más.*

Idea: lo que cede y fluye vence a lo que se queda rígido. (Dicho final como en §9.5.)

### 11.3 Pado-nelo — *La semilla que esperó* (cuento)

```owee
pado-nelo pe taro bo mora
taro bo sone-nuse
pado-nelo pe reka
«salo ka-kore»
taro-fonu-kema pe reka
«salo go»
pado-nelo pu-dure
kuna-suna pe duma
pado-nelo pe telo
nelo-maku go duma
pado-nelo, nelo-gore-pa
ke tu pu-dure, tera tu galo
```

*la semilla estaba en la tierra / en la tierra, silencio / la semilla habló: «¿dónde está la luz?» / la deidad de la tierra habló: «la luz, arriba» / la semilla esperó / la lluvia llegó / la semilla cambió / la hoja subió / la semilla, árbol / si tú esperas, el tiempo te ayuda.*

Idea: la semilla no busca la luz; **espera** a que el agua y el tiempo la lleven hacia arriba.

### 11.4 Sentencias del universo (*gora*)

**I. Nuse — el vacío**

```owee
nuse mora
nuse mude
kopa nuse, kopa kade
nado nuse, nara duma
ke nuse no, kema no mora
```

*el vacío existe / el vacío está lleno / el recipiente vacío sirve / la puerta vacía, la persona pasa / si no hay vacío, no hay cosa.*

**II. Kelo — el ciclo**

```owee
sade go duma, sade gu duma
mune go duma, mune gu duma
kuna-salo re kuna-bore, kelo
kelo no gune
gora kelo
```

*el sol sube, el sol baja / la luna sube, la luna baja / el día y la noche, un ciclo / el ciclo no termina / el mundo es ciclo.*

**III. Taro re kuna — la tierra y el cielo**

```owee
kuna go
taro gu
kuna no taro
taro no kuna
nara, kuna re taro rela-dare
```

*el cielo, arriba / la tierra, abajo / el cielo no es la tierra / la tierra no es el cielo / la persona une el cielo y la tierra.*

**IV. Suna — el agua**

```owee
suna faro-po
balo, suna taro-goda bosa
suna gu duma
suna faro-pa no nume
```

*el agua es débil / pero rompe la piedra / el agua baja / el agua no desea la fuerza.*

### 11.5 Sentencias de las plantas (*nelo*)

**V. Nelo-taro — la raíz**

```owee
nelo-taro gu mora
me nelo-taro no luma-salo
nelo-maku re nelo-lena go mora
ke nelo-taro no mora, nelo-lena no mora
```

*la raíz está abajo / yo no veo la raíz / la hoja y la flor están arriba / si no hay raíz, no hay flor.*

**VI. Nelo-gore-pa — el árbol**

```owee
nelo-gore-pa daro no
balo, nelo-gore-pa suma dure-pa-pa
nara nelo-gore-pa kade
nelo-gore-pa bosa
```

*el árbol no trabaja / pero el árbol vive muy largo / la persona usa el árbol / el árbol se rompe.*

**VII. Nelo-saro — el bosque**

```owee
nelo be sone no
nelo-saro sone
nara be faro-po
naro faro-pa
```

*una planta, ningún sonido / el bosque suena / una persona, débil / el grupo, fuerte.*

**VIII. Nelo-lena — la flor**

```owee
nelo-lena pe mora
nelo-lena pe gune
pado-nelo pe mora
suma no gune
```

*la flor existió / la flor terminó / la semilla existió / la vida no termina.*

### 11.6 Sentencias de la vida (*suma*)

**IX. Suma suna se — la vida y el agua**

```owee
suma suna se
suna duma, suma duma
suna kopa dore delo
suma tera dore delo
```

*la vida es como el agua / el agua se mueve, la vida se mueve / el agua toma la forma del recipiente / la vida toma la forma del tiempo.*

**X. Suma-gune — la muerte**

```owee
suma-pado re suma-gune, kelo
suma-gune no gune
me suma-gune no dune-saku
```

*el nacimiento y la muerte, un ciclo / la muerte no es fin / yo no temo a la muerte.*

**XI. Doma — el corazón**

```owee
ke doma malo, gora malo
ke doma saku, gora saku
doma, gora gade
```

*si el corazón está en calma, el mundo está en calma / si el corazón teme, el mundo teme / el corazón es la identidad del mundo.*

**XII. Dare no — no hacer**

```owee
me dare no
kema-fese telo
me reka no
kema-fese sone
```

*yo no hago / todo cambia / yo no hablo / todo suena.*

### 11.7 Dichos breves

```owee
nuse mude
faro-po, dure-pa
pu-dure, galo
kelo no gune
doma malo, gora malo
```

| Owee | Español |
|---|---|
| nuse mude | El vacío está lleno. |
| faro-po, dure-pa | Lo débil dura más. |
| pu-dure, galo | Esperar es ayudar. |
| kelo no gune | El ciclo no termina. |
| doma malo, gora malo | Corazón en calma, mundo en calma. |

### 11.8 Notas de vocabulario

Todas las palabras ya existían; **no se creó ninguna**. Las que más trabajo hacen en estos textos: `nuse` (vacío), `kelo` (ciclo), `dure` (duración), `faro-po` (débil), `pu-dure` (esperar), `rela-dare` (conectar), `sone-nuse` (silencio), `suma-pado` (nacimiento), `suma-gune` (muerte), `taro-goda` (piedra), `nelo-gore-pa` (árbol). Lo que sigue **pendiente de decisión** (como siempre en este documento): la puntuación propia y la posición definitiva de los interrogativos (aquí `ka-kore` va al final).

---

## 12. Relatos del universo Owee

*Autoría original (borrador, 2026-12-13).* Primer relato escrito con el vocabulario del lote 25 (narrativa y filosofía). Se puede narrar en audio con `03_Material_Ensenanza/Pronunciacion/herramientas/narrar.py`.

### 12.1 Suma tera-fese — *La vida, siempre* (relato de la creación)

**Idea:** en este relato **nada se crea**: la vida estuvo siempre, antes de toda forma, y no hay comienzo ni fin. No hay seres buenos ni malos; cada ser hace lo que le conviene, y de ese hacer sale el ciclo. El que pregunta por el bien y el mal recibe silencio y, después, una imagen. Es una idea de partida, no un dogma: se puede reescribir.

```owee
suma tera-fese mora
pado no
gune no

nuse bo, suma mora
gora bo, suma mora
dore telo
suma no telo

suma sura-kelo
suna ko duma
taro-gu bo, suma sule
nelo suma-pado
salo gura
ruma-suna suna bo mora
ruma-kuna kuna bo duma

ruma-kuna ruma-suna ruma-delo
ruma-suna saku-duma
ruma-suna suma-gune
ruma-kuna pume
ruma-kuna suma-gune
taro ra gura
nelo suma-pado
kelo no gune

nara pe rena
«ruma-kuna lafe-po ka
ruma-suna lafe-pa ka»
nara taro-go to duma
«taro-go, tu lare ka»
taro-go sone-nuse
nara suna-duma to duma
«suna-duma, tu lare ka»
suna-duma duma

nara gule reka
«suma lafe-pa no
suma lafe-po no
suma mora
kema-fese moke-lafe dare
sade kema-fese salo pema
suna gu duma
taro-gu mude»

nara karo
nara dare-no
suma-kema fese mora

suma tera-fese mora
pado no
gune no
```

*la vida existe siempre / no hay comienzo / no hay fin // en el vacío, la vida existe / en el mundo, la vida existe / las formas cambian / la vida no cambia // la vida respira / se mueve con el agua / en el valle, la vida duerme / la planta nace / recibe la luz / el pez existe en el agua / el pájaro se mueve en el cielo // el pájaro caza al pez / el pez huye / el pez muere / el pájaro come / el pájaro muere / la tierra lo recibe / la planta nace / el ciclo no termina // una persona pensó: «¿el pájaro es malo? ¿el pez es bueno?» / la persona fue a la montaña: «montaña, ¿tú sabes?» / la montaña, silencio / la persona fue al río: «río, ¿tú sabes?» / el río se movió // una persona vieja habló: «la vida no es buena / la vida no es mala / la vida existe / todo hace lo que le conviene / el sol da luz a todo / el agua baja / el valle se llena» // la persona entendió / la persona dejó ser / todos los seres existen // la vida existe siempre / no hay comienzo / no hay fin.*

**Estructura:** es un **poema-ciclo** (§3): abre y cierra con los mismos tres versos, porque no hay principio. El único `pe` (pasado) aparece cuando entra la persona que pregunta (§9.5): lo anterior es atemporal. Las respuestas del mundo son el silencio de la montaña y el movimiento del río; la persona vieja no enseña una regla sino una imagen (el agua baja, el valle se llena). El final no concluye: `dare-no` («dejar ser») es la única acción de la persona.

**Vocabulario nuevo (lote 25):** `sura-kelo` respirar, `ruma-delo` cazar, `saku-duma` huir, `suma-pado` nacer, `suma-gune` morir (glosas ampliadas), `dare-no` dejar ser, `moke-lafe` conveniencia. Pendiente de decisión (como siempre): la puntuación propia y la posición de `ka`.

### 12.2 Naku re mune — *El niño y la luna* (cuento)

**Idea:** segundo relato del universo, ahora con personajes, diálogo y una promesa. Lo que se desea tomar no se toma: se recibe. Sirve también como prueba de vocabulario para ver qué falta en un cuento corriente.

```owee
naku pe suna bo mune luma
naku mune delo nume
naku suna bo duma
mune bosa
suna bo mune-palo mora

naku doma-bosa
ruma-suna reka
«naku, tu mune delo no pode
mune tu loke bo mora
mune suna bo mora
mune kuna bo mora»

naku kuna luma
naku kuma to duma
naku suna kefe-lore pelo-reka
«me suna kefe-lore»

naku sule
mune kuma bo salo pema

salo delo no
salo gura
```

*un niño vio la luna en el agua / el niño deseó tomar la luna / el niño se movió en el agua / la luna se rompió / en el agua hubo partes de luna // el niño, tristeza / el pez habló: «niño, tú no puedes tomar la luna / la luna está en tus ojos / la luna está en el agua / la luna está en el cielo» // el niño miró el cielo / el niño fue a casa / el niño prometió cuidar el agua: «yo cuido el agua» // el niño durmió / la luna dio luz en la casa // la luz no se toma / la luz se recibe.*

**Vocabulario que usa:** `pelo-reka` (prometer), `kefe-lore` (cuidar), `suna-duma`, `mune-palo` (pedazo de luna). Lo que se echó de menos al escribirlo: «reflejo», «ola», «orilla», «asomarse» y una forma clara para el subjuntivo del deseo (aquí `nume` + verbo).

### 12.3 Pubu-nara re reka-sena — *La viajera y el mensaje* (cuento)

**Idea:** primer relato de la vida diaria con tecnología: un tren, un teléfono, un mapa, un recordatorio. Lo antiguo (la casa, el pan, el abrazo) y lo nuevo conviven sin pelearse. Cierra con la misma imagen del 12.2: el cariño, como la luz, no se toma, se recibe. El nombre propio *Rosa* se escribe por el sonido (Gramática §14).

```owee
Rosa pe pubu-nara
Rosa larope bo duma
kuna-suna larope loke-nado bo mora
Rosa lu kore to duma

pegu sone
reka-sena gura
«Rosa
kuma bo salo mora
tabu mora
gono mora
me tu pu-dure»
pade-bufu reka-sena dare

Rosa reka-sena lodu
Rosa kuma mena-kera
Rosa kore-sena luma
kuma lu mora
mena-reka sone
«pade-bufu shuse»

Rosa doma-bosa
Rosa rena
«me lu duma
me kuma to duma ka»

Rosa dese dare
duma-kuma bo Rosa larope tame delo
larope pe-duma

kuna-suna gune
salo kuna bo mora
kuma-nado bure
pade-bufu mora
defupe

Rosa lena-dune
tabu shome mora
gono shome mora

lu duma
le mora
reka-sena no bosa
lore delo no
lore gura
```

*una viajera / la viajera iba en el tren / la lluvia estaba en la ventana del tren / la viajera iba a un lugar lejano // el teléfono sonó / recibió un mensaje: «Rosa, en la casa hay luz / hay pan / hay té / yo te espero» / la madre había enviado el mensaje // Rosa leyó el mensaje / Rosa recordó la casa / Rosa miró el mapa / la casa estaba lejos / el recordatorio sonó: «llama a mamá» // Rosa, tristeza / Rosa pensó: «yo me voy lejos / ¿yo voy a casa?» // Rosa decidió / en la estación Rosa tomó otro tren / el tren volvió // la lluvia terminó / hubo luz en el cielo / la puerta de la casa se abrió / la madre estaba / un abrazo // Rosa, feliz / el pan, calor / el té, calor // lo lejano, lo cercano / el mensaje no se rompe / el cariño no se toma / el cariño se recibe.*

**Estructura:** el único `pe` (pasado) va en el primer verso y vale para todo el relato (§9.5). Tres momentos: el viaje (lejos), el mensaje (la duda) y la vuelta (cerca); `lu duma / le mora` (lo lejano se mueve, lo cercano está) los junta al final. Los tres objetos digitales (`reka-sena`, `kore-sena`, `mena-reka`) no sustituyen lo humano: llevan a él.

**Vocabulario que usa (de los lotes 28-39):** `reka-sena` mensaje, `kore-sena` mapa, `mena-reka` recordatorio, `mena-kera` recordar, `duma-kuma` estación, `lena-dune` feliz, `pu-dure` esperar, `pe-duma` volver. Lo que se echó de menos: «mirar» (se usó `luma`), «decidir» (se usó `dese dare`), «olor», «sonreír».

### 12.4 Naku sule — *Naku duerme* (canción de cuna)

**Idea:** cuarto texto del mundo, ahora canción. Continúa el final del 12.2 (el niño duerme y la luna da luz en la casa) pero desde la casa y de noche: la madre canta, el agua suena suave y todo se queda cerca. No lleva marcador de tiempo: una canción siempre es ahora. Cierra con la imagen que ya conocemos: la luz no se toma, se recibe.

```owee
kuna-bore mora
mune kuna bo mora
mune-salo naku kuma bo pema

suna sone lena
sade-lu kuna bo mora
sade-lu naku luma

pade-bufu naku defupe
pade-bufu naku kefe-lore
pade-bufu sabe-sone

naku loke kose
naku sule
naku faro-gura

fusu-pado sade mora
fusu-pado naku mora

salo delo no
salo gura
```

*es de noche / la luna está en el cielo / la luz de luna da a la casa de Naku // el agua suena agradable / las estrellas están en el cielo / las estrellas miran a Naku // la madre abraza a Naku / la madre cuida a Naku / la madre canta // Naku cierra los ojos / Naku duerme / Naku descansa // al amanecer el sol está / al amanecer Naku está // la luz no se toma / la luz se recibe.*

**Estructura:** cuatro estrofas de tres versos, más un dístico final. Cada estrofa sube un escalón: el mundo (noche, luna), el cuidado (abrazo, canto), el sueño (ojos, descanso) y la promesa del amanecer. `mora` repite como un latido; el cierre repite el 12.2.

**Vocabulario que usa:** todo existente (`kuna-bore` noche, `mune-salo` luz de luna, `sade-lu` estrella, `defupe` abrazar, `kefe-lore` cuidar, `sabe-sone` cantar, `faro-gura` descansar, `fusu-pado` amanecer). No se echó de menos ninguna palabra.

### 12.5 Ku re nuse — *Los seis y el vacío* (epopeya)

**Idea:** el mito mayor del mundo de Owee, pensado desde el Tao pero dicho en Owee. No hay un dios creador ni una guerra de bien contra mal. Del **vacío** (`nuse`) sale la luz, la luz se hace dos con la oscuridad, y de la unión sale todo. Los **seis** poderes (tierra, agua, fuego, aire, luz, oscuridad) son las fuerzas mayores del mundo, y los dioses se parecen a ellos, pero ninguno manda: cada uno cree que debe mandar (`bade`) y se equivoca. El fuego, el más fuerte, se gasta a sí mismo hasta debilitarse (los seis no mueren: se debilitan y se fortalecen por turnos, como los dioses); la montaña no responde; el agua cede, baja, y todo viene a ella. La persona vieja enseña con una vasija: lo que se usa es el vacío. Al final los seis giran en un círculo en que cada uno se debilita para que el siguiente se fortalezca, y todo regresa al vacío. Es un mito (`fonu`), no un dogma: se puede reescribir.

```owee
nuse mora
sone no
salo no
kema no
nuse reka no
nuse pado no
nuse gune no

nuse sura-gura
salo mora
salo bo, bore mora
du mora
salo ko bore rela
ga mora
ga kema-fese pema

taro mora
suna mora
pore mora
sura mora
salo mora
bore mora
ku mora

pore pe reka
«me faro-pa
me kema-fese kade
me bade»

sura reka
«me duma
me kema-fese to duma
me bade»

salo reka
«me kema-fese luma
me bade»

bore reka
«me kema-fese lobe
me bade»

taro-go sone-nuse
suna reka no

pore taro-go delo nume
pore taro-go bo mora
pore faro-pa
pore kema-fese kade
pore kema-fese delo
pore faro no
pore faro-po

taro-go mora
taro-go dure

suna gu duma
suna taro-go delo no
suna taro-go to duma
suna taro-gu bo mora
suna bade no

kema-fese suna to duma
suna kema-fese pema
suna lafe-pa

nara gule kopa luma
nara gule reka
«kopa taro kade no
kopa nuse kade
kuma bo, nuse kade
nuse kema-fese pema»

nara rena
«ku mora
me ku bo be to duma ka»

nara gule reka
«be to no
ku kelo mora
nuse ku gura
nuse ku pema»

pore faro-po, taro faro-pa
taro faro-po, suna faro-pa
suna faro-po, sura faro-pa
sura faro-po, salo faro-pa
salo faro-po, bore faro-pa
bore faro-po, pore faro-pa

kelo gune no
nuse mora
nuse bo, ku mora
ku bo, nuse mora
```

*el vacío existe / no hay sonido / no hay luz / no hay cosa / el vacío no habla / no tiene comienzo / no tiene fin // el vacío respira / la luz existe / en la luz, la oscuridad existe / son dos / la luz y la oscuridad se unen / son tres / los tres dan todas las cosas // la tierra existe / el agua existe / el fuego existe / el aire existe / la luz existe / la oscuridad existe / son seis // el fuego habló: «yo soy fuerte / yo uso todo / yo mando» / el aire habló: «yo me muevo / yo voy a todo / yo mando» / la luz habló: «yo veo todo / yo mando» / la oscuridad habló: «yo cubro todo / yo mando» / la montaña, silencio / el agua no habló // el fuego quiso tomar la montaña / el fuego estaba en la montaña / el fuego era fuerte / el fuego gastó todo / el fuego tomó todo / el fuego perdió su fuerza / el fuego se debilitó // la montaña existe / la montaña dura // el agua baja / el agua no toma la montaña / el agua va hacia la montaña (la rodea) / el agua está en el valle / el agua no manda // todo va hacia el agua / el agua da a todo / el agua es grande // la persona vieja miró una vasija / la persona vieja habló: «de la vasija no se usa la tierra / de la vasija se usa el vacío / en la casa se usa el vacío / el vacío da todo» // una persona pensó: «los seis existen / ¿a cuál de ellos voy?» // la persona vieja habló: «a ninguno / los seis son un ciclo / el vacío recibe a los seis / el vacío da a los seis» // el fuego se debilita, la tierra se fortalece / la tierra se debilita, el agua se fortalece / el agua se debilita, el aire se fortalece / el aire se debilita, la luz se fortalece / la luz se debilita, la oscuridad se fortalece / la oscuridad se debilita, el fuego se fortalece // el ciclo no termina / el vacío existe / en el vacío, los seis existen / en los seis, el vacío existe.*

**Estructura:** ocho cantos sin título (la separación en blanco es el canto): 1 el vacío, 2 el aliento (uno, dos, tres), 3 los seis, 4 la disputa por mandar, 5 el fuego y la montaña, 6 el agua, 7 la vasija y la persona vieja, 8 el círculo. Abre y cierra con `nuse mora`, como `12.1` abre y cierra con la vida: no hay principio. El único `pe` está en el primer verso que cuenta un hecho (el fuego habla): lo anterior es atemporal. Los números son los de la lengua: `be` 1, `du` 2, `ga` 3, `ku` 6.

**Filosofía que lleva (para el autor):**
- *El vacío es lo que se usa* (la vasija, la casa): el vacío no es falta, es lo que permite.
- *Lo blando vence a lo duro*: el agua cede y llega a todas partes; el fuego fuerte se acaba.
- *Quien manda se gasta; quien no manda es buscado.*
- *Nadie es dios mayor:* los seis y el vacío forman un ciclo, igual que la vida del 12.1.
- *No hay camino que elegir:* a la persona que pregunta «¿a cuál sigo?» se le responde «a ninguno».

**Vocabulario que usa:** todo existente. Lo que se echó de menos: «dios/deidad» (se usó «los seis» y `fonu`), «ceder/humildad» (se mostró con el acto del agua), «uno» como pronombre y «cada uno», «rodear». Posibles palabras para un próximo lote si la apruebas.

### 12.6 Kefe-kema re noke-pore — *El guardián y el incienso* (leyenda)

**Idea:** primera leyenda de los dioses (Mundo 0.1 §6). Una persona cansada agradece al bosque y enciende incienso; un dios que hay en el bosque se vuelve guardián. No puede tocarla ni detenerla: solo hace ruido. La persona entiende y se salva sola. Nadie ve al dios y nadie le debe nada: el agradecimiento se da y se recibe. Cierra con la imagen de la luz de los relatos anteriores, ahora con `gura-lena`.

```owee
nara pe nelo-saro bo duma
nara faro-po
nara nelo-saro luma
«gura-lena, nelo-saro»
nara noke-pore pore dare
noke-pore sura bo duma
noke-pore kuna to duma

ruma-kuna nelo bo mora
ruma-kuna sone-dabo
suna-duma pa duma
nara suna-duma luma no
ruma-kuna nara delo no
ruma-kuna sone-dabo
nara karo

nara suna-duma selo-duma
nara kuma to duma

noke-pore sura bo mora
kefe-kema noke-pore lena
kefe-kema faro-pa
kefe-kema nara luma no
nara kefe-kema lare no
nara lena-dune

gura-lena delo no
gura-lena gura
```

*una persona iba por el bosque / la persona, cansada / miró el bosque: «gracias, bosque» / hizo fuego con incienso / el olor se movió en el aire / el olor fue al cielo // en el árbol había un pájaro / el pájaro hizo ruido / el río crecía / la persona no miraba el río / el pájaro no tomó a la persona (no la tocó, solo avisó) / el pájaro siguió haciendo ruido / la persona entendió // la persona rodeó el río / la persona fue a casa // el olor seguía en el aire / el guardián, el olor le agrada / el guardián, más fuerte / el guardián no miró a la persona / la persona no conoció al guardián / la persona, feliz // el agradecimiento no se toma / el agradecimiento se recibe.*

**Estructura:** tres momentos: el gesto (agradecer y ofrecer), el aviso (el ruido, sin tocar) y la vuelta (olor, fuerza, silencio). El único `pe` está en el primer verso. El guardián tiene forma de pájaro (`ruma-kuna`), pero ni la persona ni el relato dicen que sea un dios: eso lo sabe quien conoce el mundo (§6). Respeta las reglas: no ataca, no toca, solo advierte; se fortalece con el olor; la persona no sabe nada.

**Vocabulario nuevo (lote 41):** `noke-pore` incienso, `kefe-kema` guardián, `selo-duma` rodear, `noke-pema` ofrenda, `suma-dore` encarnar, `pe-suma-dore` reencarnar, `dema-reka` advertir, `nado-pema` ceder, `po-gade-dune` humildad. Para «dios» se usa la forma ya existente `kuna-nara` (su glosa se amplió a «deidad / dios»).

### 12.7 Fonu-kema re suma — *El dios y la vida* (leyenda)

**Idea:** segunda leyenda de los dioses (Mundo 0.1 §6). Un dios (`fonu-kema`) que recibe mucho olor encuentra la oportunidad de encarnar. Nace como persona común, sin poderes y sin recordar que fue dios; vive, envejece y muere. Nadie sabe qué hay después: unos dicen que descanso, otros que desaparecer. El texto no responde, como pide el mundo (la gran incógnita). Las huellas del dios son solo una tristeza sin causa (`pe-nume`) ante la montaña y el cielo.

```owee
fonu-kema pe taro-go bo mora
fonu-kema noke-pema gura
noke-pore sura bo duma
fonu-kema faro-pa
fonu-kema suma lore
fonu-kema nara luma
fonu-kema suma-dore nume

suma-dore
naku mora
naku fonu-kema mena no
naku faro no
pade-bufu naku defupe

naku gore-pa
naku suna-duma luma
naku taro-go luma
naku kuna luma
naku pe-nume
naku lare no

nara gule
nara sule
nara suma-gune

nara reka: «sule»
nara reka: «nuse»
lare no
suma mora
```

*un dios estaba en la montaña / el dios recibió ofrendas / el olor del incienso iba por el aire / el dios, más fuerte / el dios quería la vida / el dios miró a las personas / el dios quiso encarnar // encarnó / hubo un niño / el niño no recordaba al dios / el niño no tenía fuerza / la madre abrazó al niño // el niño creció / el niño miró el río / el niño miró la montaña / el niño miró el cielo / el niño, nostalgia / el niño no sabía por qué // la persona, vieja / la persona durmió / la persona murió // unos dicen: «descanso» / otros dicen: «vacío» / no se sabe / la vida existe.*

**Estructura:** tres momentos, igual que el 12.6: el dios (se llena de olor y quiere vivir), el niño (nace sin memoria, con una nostalgia sin causa) y la persona (envejece y muere). El único `pe` va en el primer verso. El final deja abierta la gran incógnita: dos respuestas posibles y `lare no` («no se sabe»), y cierra con `suma mora`, la misma afirmación de los relatos anteriores. El dios nunca muere: lo que muere es la persona.

**Vocabulario:** todo existente (lotes 25-41); «dios» se dice ahora `fonu-kema` (ser sagrado), y `kuna-nara` queda para quien un humano llama «dios» por un talento especial.

### 12.8 Pubu-fonu Kefe-nara — *El largo regreso de Kefe-nara* (epopeya)

**Idea:** relato de viaje y regreso a casa, a la manera de la Odisea, con la filosofía del 12.5 y las reglas de los dioses del mundo de Owee (no tocan a las personas, solo advierten; se alimentan de olores; no mueren, se debilitan). **Personajes** (nombres de persona, hechos con palabras de la lengua): **Kefe-nara Fagosu-naku** (el que vuelve), sus compañeros **Lore-nara**, **Lena-nara**, **Petodu-nara**, **Fale-lena**, **Karo-kuna** (el que entiende), **Pa-nume-mopu** (el de gran deseo) y **Ranu-lena**; en casa esperan **Mela-kefe**, **Pema-kema** y **Sade-tera**. Dioses: `suna-fonu-kema` (agua), `pore-fonu-kema` (fuego), `sura-fonu-kema` (aire), `mune-fonu-kema` (luna), `suma-fonu-kema` (vida) y `gune-fonu-kema` (fin).

**Canto 1 — La comunidad de los dioses**

```owee
fonu-kema saro mora
fonu-kema kema-fese suma gura
suma fonu-kema gura no

mune-fonu-kema reka
«Kefe-nara kuma to duma nume»
sura-fonu-kema reka
«me sura dare»
suna-fonu-kema reka
«me suna bo mora
me Kefe-nara luma»
pore-fonu-kema reka
«me noke-luma nume»

fonu-kema kema-fese suma-dore nume
suma-fonu-kema sone-nuse
gune-fonu-kema sone-nuse
```

**Canto 2 — La partida**

```owee
Kefe-nara Fagosu-naku pe kuma-pado bo mora
Kefe-nara pubu nume
Kefe-nara suna-meka dare

reme-nara bo suna-meka bo duma-bo
Lore-nara
Lena-nara
Petodu-nara
Fale-lena
Karo-kuna
Pa-nume-mopu
Ranu-lena

Mela-kefe kuma bo mora
Sade-tera kuma bo mora
Pema-kema kuma bo mora

Mela-kefe reka
«kuma bo me pu-dure»
Pema-kema salo pema
Kefe-nara salo gura

suna-meka suna-meka-kuma ba duma
```

**Canto 3 — El mar**

```owee
suna-gore-pa sone
suna-fonu-kema suna bo mora
suna-fonu-kema sone-dabo
kuna-faro-suna pu-duma

Karo-kuna karo
«suna-fonu-kema dema-reka»
Kefe-nara noke-pema dare
noke-pore sura bo duma
suna-fonu-kema noke lena
suna-fonu-kema faro-pa

suna-fonu-kema suna-meka delo no
kuna-faro-suna duma
Fale-lena saku
Lena-nara saku
Kefe-nara dune-malo

kuna-faro-suna gune
suna-meka suna-taro to duma
```

**Canto 4 — La isla del fuego**

```owee
suna-taro bo pore mora
pore-fonu-kema pore bo mora
bupo pore-salo-dare
noke-luma lena

Pa-nume-mopu fame-moke
Pa-nume-mopu pume nume
Kefe-nara reka
«noke pore-fonu-kema pume
bupo kema-fese nara pume no»

Pa-nume-mopu bupo delo
pore pa
pore-fonu-kema faro-po

reme-nara suna-meka to duma
Lore-nara Pa-nume-mopu delo

Pa-nume-mopu po-gade-dune kera
Pa-nume-mopu reka
«me nume pa
me nume po»
```

**Canto 5 — La montaña del silencio**

```owee
taro-go sone-nuse
Kefe-nara reka
«taro-go, kuma to duma ka»
taro-go sone-nuse

reme-nara reka
«taro-go reka no»
Karo-kuna reka
«sone-nuse reka»

taro-nuse bo patofe mora
bado-seta mora
Fale-lena bado-seta luma
Ranu-lena bado-seta luma
Lore-nara reka
«bado-seta delo no
duma mora»

Petodu-nara reka
«suna-duma duma
suna-duma kuma to duma»
reme-nara suna-duma luma-sone-paku
Lena-nara reka
«suna-duma, tu lare ka»
suna-duma duma
```

**Canto 6 — El regreso**

```owee
sura-fonu-kema sura dare
suna-meka sura gura
kuna-bore mora
mune salo pema

sade-tera

Kefe-nara kuma-pado luma
kuma-pado lu mora
kuma-pado le mora

botu Kefe-nara luma
botu lena-dune
botu sone

Mela-kefe nado bure
Mela-kefe defupe
Pema-kema salo pema
Sade-tera noke-luma

Kefe-nara kema-fese pema
Kefe-nara kema-fese gura

ruma-kuna nelo bo mora
Kefe-nara kefe-kema lare no
fonu-kema lu mora

lore delo no
lore gura
```

**Resumen:**

1. **La comunidad de los dioses.** Los dioses reciben vida y la vida no recibe de ellos. La luna quiere que Kefe-nara vuelva a casa, el aire hará viento, el agua lo mira, el fuego desea olores. Todos quieren encarnar; la vida y el fin callan.
2. **La partida.** Kefe-nara Fagosu-naku construye un barco y parte con siete compañeros. En casa esperan Mela-kefe, Sade-tera y Pema-kema; ella le da una luz y él la recibe.
3. **El mar.** El dios del agua hace ruido antes de la tormenta; Karo-kuna lo entiende y Kefe-nara ofrece incienso. El dios no toca el barco, la tormenta pasa y llegan a una isla.
4. **La isla del fuego.** Pa-nume-mopu, con hambre, toma el pollo asado de la ofrenda. El fuego crece y el dios del fuego se debilita a sí mismo. Nadie castiga: es lo que pasa. Pa-nume-mopu aprende humildad.
5. **La montaña del silencio.** La montaña no responde y Karo-kuna entiende que el silencio es la respuesta. En la cueva hay oro; Lore-nara dice que no se toma, y el grupo sigue al río, que lleva a casa.
6. **El regreso.** El dios del aire hace viento; de noche, la luna da luz. Kefe-nara llega, el perro lo reconoce, Mela-kefe lo abraza, y él da y recibe todo. Un pájaro lo vigila desde el árbol; no sabe que es un guardián. Cierra: el cariño no se toma, se recibe.

**Nota de diseño:** respeta el mundo: los dioses solo advierten y hacen ruido, no tocan ni castigan; los daños salen de lo que hacen las personas.

### 12.9 Faro-naku re Lare-naku — *Los dos hijos del viejo dios* (cántico)

**Idea:** a la manera de las historias de Odín, Thor y Loki, pero con la mirada de Owee. Un dios viejo cría a dos niños que no son hermanos de sangre: uno fuerte, otro agudo. El dios no puede tocarlos (un dios no toca a las personas); solo los cuida de lejos, con señales y con lo que hace de la tierra. Nadie es malo: el agudo bromea, el fuerte rompe, y el río se llena. Al final la vida, que no es buena ni mala (`suma dema`, `suma salo`), los separa, y cada uno sigue su camino. Es un cántico: cada estrofa repite el estribillo `sare no, sare` («no son hermanos, son hermanos»).

```owee
fonu-kema gule pe suna-duma bo mora
fonu-kema naku du luma
be suna-duma bo mora
be taro-go bo mora
naku du mela no
sare no, sare

fonu-kema naku du delo no
fonu-kema naku du kefe-lore
fonu-kema nelo-fame dare
fonu-kema sone-dabo
naku du pume
sare no, sare

Faro-naku faro-pa
Faro-naku taro-go delo
Lare-naku lare-pa
Lare-naku sabe-lena
Lare-naku tare-no reka
Faro-naku reka
«tu sare»
Lare-naku reka
«sare, suma-suna no»
sare no, sare

Lare-naku suna-duma to tare-no reka
suna-duma pa
saro bo suna mude

Faro-naku suna-duma kose
Faro-naku maku bosa
Faro-naku faro-po
Lare-naku doma-bosa
Faro-naku reka
«tu tare-no»
Lare-naku reka
«tu faro no lare»
sare no, sare

fonu-kema duma-ba
fonu-kema delo no
fonu-kema sena-pema
«suma dema
suma salo
suma mora»

Faro-naku taro-go to duma
Lare-naku suna-duma to duma
tulupo

fonu-kema suna-duma bo mora
fonu-kema faro-po
noke lena
naku du lu mora
naku du lore gura
sare no, sare
```

*un dios viejo estaba en el río / el dios vio a dos niños / uno estaba en el río / uno estaba en la montaña / los dos niños no tenían familia / no son hermanos, son hermanos // el dios no tocó a los niños / el dios cuidó a los niños / el dios hizo pan / el dios hizo ruido / los dos niños comieron / no son hermanos, son hermanos // Faro-naku, fuerte / Faro-naku levantaba la montaña / Lare-naku, agudo / Lare-naku reía / Lare-naku decía cosas falsas / Faro-naku dijo: «eres mi hermano» / Lare-naku dijo: «hermano, no de sangre» / no son hermanos, son hermanos // Lare-naku dijo una broma al río / el río creció / la comunidad se llenó de agua / Faro-naku cerró el río / Faro-naku se rompió las manos / Faro-naku, sin fuerza / Lare-naku, tristeza / Faro-naku dijo: «tú mientes» / Lare-naku dijo: «tú eres fuerte pero no sabes» / no son hermanos, son hermanos // el dios salió / el dios no tocó a nadie / el dios envió una señal: «vivir es difícil / vivir es luz / la vida existe» // Faro-naku fue a la montaña / Lare-naku fue al río / libres // el dios, en el río / el dios, sin fuerza / olor agradable / los dos niños, lejos / los dos niños dieron afecto y lo recibieron / no son hermanos, son hermanos.*

**Estructura:** cuatro movimientos (la crianza, los dos niños, el río, la partida) unidos por el estribillo. El único `pe` va en el primer verso. El dios cumple las reglas de §6: no toca, no castiga, crea una forma (`nelo-fame`), hace ruido y envía una señal; al final se debilita y se alimenta del olor. La «desgracia de vivir» no se dice como queja: se dice como mitad de la vida (`dema` y `salo`).

### 12.10 Mapegu re taro-go — *El mono y la montaña* (cántico)

**Idea:** a la manera del Rey Mono. Un mono nace de la piedra, aprende a transformarse y quiere ser dios. Come el fruto de la vida (`gesho`), reta al cielo y los dioses, que no pueden tocarlo, se debilitan al perseguirlo. El dios viejo no lo castiga: lo deja donde ya estaba, bajo la montaña, es decir, encerrado en la realidad (§6). Cinco ciclos de silencio después pasa un viajero, agradece a la montaña y deja incienso; el mono sale, acompaña al viajero en su camino y aprende la humildad. Al final no es dios ni rey: se queda en el bosque y muere como mono. Lo que haya después, nadie lo sabe.

```owee
taro bo mapegu pe mora
taro-go bo mapegu pe suma-pado
mapegu faro-pa
mapegu tume lare
mapegu fela-nara luma
fela-nara reka
«telo-dore lare»
mapegu telo-dore tase
mapegu pa-fese kuna duma
tulupo

mapegu fonu-kema nume
mapegu gesho pume
gesho suma pema
mapegu pu-gune no

fonu-kema gule reka
«mapegu, suma bo mora
fonu-kema suma gura
fonu-kema lafe-pa no»
mapegu reka
«me fonu-kema»

mapegu kuna to duma
fonu-kema mapegu delo no
fonu-kema faro-po
fonu-kema faro-po
fonu-kema faro-po
mapegu kuna bo duma
mapegu mune delo nume

fonu-kema gule reka no
fonu-kema gule taro-go dare
taro-go mapegu bo mora
mapegu sone-nuse
mapegu dure
mapegu dure
mapegu dure

pubu-nara taro-go bo duma
pubu-nara reka
«gura-lena, taro-go»
pubu-nara noke-pore pore dare
taro-go sone-nuse
mapegu loke bure
taro-go bure

mapegu pubu-nara luma
«tu fela-nara ka»
pubu-nara reka
«me tase»
mapegu pubu-nara bo duma
mapegu pubu-nara kefe-lore
mapegu po-gade-dune tase

mapegu nelo-saro bo mora
mapegu sule
mapegu suma-gune
nelo-fame suma-pado
nelo-saro suma gura
suma mora
```

*en la piedra hubo un mono / en la montaña nació un mono / el mono, fuerte / el mono, de cabeza aguda / el mono vio a un maestro / el maestro dijo: «sabe transformar» / el mono aprendió a transformarse / el mono voló más que el cielo / libre // el mono quiso ser dios / el mono comió gesho / gesho da vida / el mono no tuvo fin // el dios viejo dijo: «mono, la vida existe / los dioses reciben vida / el dios no es mejor» / el mono dijo: «yo soy dios» // el mono fue al cielo / el dios no tocó al mono / el dios, sin fuerza / sin fuerza / sin fuerza / el mono, en el cielo / el mono quiso tomar la luna // el dios viejo no habló / el dios viejo hizo la montaña / en la montaña estaba el mono / el mono, silencio / el mono duró / duró / duró // un viajero iba a la montaña / el viajero dijo: «gracias, montaña» / el viajero hizo fuego con incienso / la montaña, silencio / el mono abrió los ojos / la montaña se abrió // el mono vio al viajero: «¿eres maestro?» / el viajero dijo: «yo aprendo» / el mono fue con el viajero / el mono cuidó al viajero / el mono aprendió humildad // el mono estaba en el bosque / el mono durmió / el mono murió / la planta nació / el bosque recibió vida / la vida existe.*

**Estructura:** seis movimientos como el ciclo de una vida: nacer, querer ser dios, reto, encierro, liberación sin tocar, vuelta. El único `pe` va en el primer verso. La prisión no es castigo: es la forma que el dios viejo puede hacer (crea la montaña). La liberación llega por el agradecimiento y la ofrenda, no por una fuerza. `po-gade-dune tase` (aprendió humildad) es el único «milagro»; el final repite el cierre de 12.1.

### 12.11 Sura-sone re Duma-sena — *La flauta y la flecha* (cántico)

**Idea:** a la manera de la historia de Krishna y el campo de batalla. Un pastor que toca la flauta es llamado «un dios» por las personas (`kuna-nara`) por cómo da calma, pero no es un dios. Un arquero, en el campo donde dos grupos de una misma familia van a pelear, deja su arco. El pastor no le manda ni le promete: le enseña a actuar sin desear el fruto. Es la misma enseñanza del agua del 12.5, dicha como cántico: haz lo que te toca, no te aferres a lo que sale.

```owee
Sura-sone chuku bo duma
Sura-sone sura-sone tada
sone lena
ruma lena-dune
nara lena-dune
nara Sura-sone kuna-nara reka
Sura-sone sabe-lena
«me kuna-nara no»

naro du pe mela mora
naro du faro-tada nume
kore bure mora
Duma-sena geru bo mora
Duma-sena duma-sena delo
Duma-sena luma
«naro du me mela»
Duma-sena duma-sena kose
Duma-sena doma-bosa

Sura-sone Duma-sena luma
Sura-sone reka no
Sura-sone sura-sone tada
sone malo
Sura-sone reka
«pelo, daro
nelo-fame nume no
nelo-fame kera no
kera nume no»

Duma-sena reka
«me daro
me nelo-fame nume no
me tume po»
Sura-sone reka
«suna duma
suna gu duma
suna pe-duma no
suna daro
suna nume no»

Duma-sena duma-sena delo
Duma-sena pelo gura
faro-tada pu-gune
Duma-sena lare no
Duma-sena doma-bosa no

Sura-sone suna-duma to duma
Sura-sone chuku to duma
Sura-sone sura-sone tada
sone malo
nara Sura-sone luma-no
suma mora
```

*el pastor iba con las vacas / el pastor tocó la flauta / el sonido, agradable / el animal, feliz / la gente, feliz / la gente llamó «dios» al pastor / el pastor rió: «yo no soy dios» // dos grupos de una misma familia iban a pelear / los dos querían batalla / el campo estaba abierto / el arquero estaba en su carro / el arquero tomó su flecha / el arquero miró: «los dos son mi familia» / el arquero dejó su flecha / el arquero, tristeza // el pastor miró al arquero / el pastor no habló / el pastor tocó la flauta / el sonido, calma / el pastor dijo: «tu deber: actúa / no desees el fruto / no tomes el fruto / no busques tomar» // el arquero dijo: «yo actúo / yo no deseo el fruto / yo, en calma interior» / el pastor dijo: «el agua se mueve / el agua baja / el agua no vuelve atrás / el agua actúa / el agua no desea» // el arquero tomó la flecha / el arquero recibió su deber / la batalla terminó / el arquero no sabía / el arquero, sin tristeza // el pastor fue al río / el pastor fue con las vacas / el pastor tocó la flauta / el sonido, calma / las personas no vieron al pastor / la vida existe.*

**Estructura:** tres tiempos: el pastor y la flauta (la calma), el campo y la duda (el arco abajo), y la enseñanza (sin palabras primero, con la flauta; después con el agua). El único `pe` va en el verso del campo, cuando entra el hecho. El pastor es un humano al que el pueblo llama «dios» por su talento: `kuna-nara` ahora se usa para eso (Mundo 0.1 §6), no para un dios de verdad. Termina como el 12.1: la vida existe, y quien enseñó no queda como figura.

## 13. Expresiones del mundo de Owee

*Borrador de trabajo (2026-12-15). Son frases hechas, gritos, juramentos, bendiciones, proverbios y epítetos para usar en relatos, cantos y ceremonias del mundo de Owee. Solo usan palabras existentes (lotes 1-47). Nada es canon hasta que el autor lo apruebe. Los principios del mundo (Mundo_Owee_0.1.md) mandan: nada es bueno ni malo; lo importante se recibe, no se toma; los dioses solo se debilitan; la guerra existe pero nadie es malo por hacerla.*

### 13.1 Saludos, despedidas y cortesía

```owee
lena-fusu
reme-gura, pubu-nara
suma mora, pu-reme
gura-lena
bosa-rude
```

*buenos días // bienvenida, viajera // la vida existe, hasta la próxima // gracias // perdón.* La despedida lleva siempre `suma mora`: ninguna despedida es un final.

### 13.2 Brindis y pésame

```owee
lena-nobe-reka
suma gura
suma pema

doma-bosa-reka
suma mora
me le mora
```

*brindis: se recibe la vida, se da la vida // pésame: la vida existe, yo estoy cerca.* Quien da el pésame no consuela con palabras: se queda cerca (`le mora`).

### 13.3 Juramento, bendición y maldición

```owee
tare-pelo-reka
me suna gu duma

fonu-lena-reka
tu salo gura

bosa-reka
tu pore faro-po
```

*juramento: yo bajo como el agua (es decir, yo cedo, no me elevo) // bendición: que recibas luz // maldición: que se te debilite el fuego.* La maldición de Owee no desea la muerte (nadie muere): desea que la ambición (el fuego) se debilite. Es la peor frase que se dice.

### 13.4 Plegarias y ofrendas

```owee
fonu-kema-reka
fonu-kema, noke-pema
fonu-kema, faro gura

fonu-sabe-sone
fonu-kema mora
suma mora
salo mora
```

*plegaria: dios, ofrenda; dios, recibe fuerza // himno: el dios existe, la vida existe, la luz existe.* La plegaria no pide nada: da olor y da fuerza. El himno solo afirma.

### 13.5 Caza

```owee
ruma-delo-nara reka
«ruma, gura-lena»
ruma-delo-nara reka
«me suma gura
tu suma pema»
```

*el cazador dice: «animal, gracias» // el cazador dice: «yo recibo la vida, tú das la vida».* El cazador agradece siempre antes de comer: cazar es recibir.

### 13.6 Deporte

```owee
faro-lena-kore
faro-lena-seta
lurufa nume no
lena nume

lurufa-no
pa tase
```

*en el estadio, en el torneo, no se desea la victoria, se desea el juego // en la derrota, se aprende más.* El grito de ánimo es `faro-pa`, «fuerte»; el de despedida del juego, `pu-reme`.

### 13.7 Guerra

```owee
naro-bade reka
«suna duma
naro duma»

naro-malo-tera
naro du reme-nara

saku-nara reka
«saku mora»
naro-bade reka
«saku-no tase»
```

*el jefe dice: «como el agua se mueve, el grupo se mueve» (grito de guerra, sin odio) // en la tregua (`naro-malo-tera`), los dos grupos son amigos // el cobarde dice: «el miedo existe»; el jefe dice: «el valor se aprende».* Nadie es malo por pelear y nadie es malo por temer. El cobarde no es castigado: se le enseña.

### 13.8 Proverbios (`gule-reka`)

```owee
suna gu duma, suna gura
taro-go sone-nuse reka
kopa nuse kade
salo delo no, salo gura
fonu-kema suma gura
suma fonu-kema gura no
```

*el agua baja y recibe // la montaña calla y responde // de la vasija se usa el vacío // la luz no se toma, se recibe // el dios recibe la vida // la vida no recibe del dios.* Son los seis proverbios mayores del mundo: resumen los relatos 12.1 a 12.7.

### 13.9 Epítetos (para nombrar sin nombre propio)

```owee
suna-duma gule
taro-go sone-nuse
sade salo-pa
pore-fonu-kema faro-pa
mune-fonu-kema gule
```

*el río viejo, la montaña callada, el sol de mucha luz, el dios fuerte del fuego, el dios viejo de la luna.* Como en los poemas antiguos, un nombre se acompaña de una cualidad fija y no se cambia.

## 14. Expresiones de la vida diaria

*Frases hechas para los relatos del mundo de Owee: amor, enfado, humor, trabajo, nacimiento, casamiento y vejez. Mismas reglas que el §13: palabras existentes, nada es bueno ni malo, lo importante se recibe.*

### 14.1 Cortejo

```owee
lore-kera-nume
«tu le mora ka»
«me tu lore-pado»
lore delo no
lore gura
```

*cortejar: «¿estás cerca?» // «yo me enamoré de ti» // el afecto no se toma, se recibe.* Cortejar es preguntar si el otro está cerca; no hay conquista.

### 14.2 Enfado

```owee
fada-pa
«me fada»
sone-nuse

fada duma
fada gune
```

*la ira: «yo estoy enojado» / silencio // el enojo se mueve, el enojo termina.* Ante un insulto (`fada-reka`) no se responde: se calla (`sone-nuse`).

### 14.3 Humor

```owee
tare-no-lena
sabe-lena-pa
sabe-lena suma gura
bosa-sabe
sone-nuse
```

*la broma / la carcajada / la risa recibe la vida // la burla / silencio.* La risa se comparte; la burla se deja sin respuesta.

### 14.4 Trabajo y comercio

```owee
bado pa
bado po
bado se
kume gune

daro gune
malo mora
```

*el valor sube / el valor baja / el valor es igual / el trato termina // el trabajo termina / la calma existe.* Se regatea subiendo y bajando hasta que el valor es igual (`bado se`). Al terminar el trabajo se dice siempre `malo mora`.

### 14.5 Nacimiento

```owee
suma-pado
salo gura
sena-nara pema
naku gura-lena
```

*el nacimiento / recibe luz / se da el nombre / gracias por el niño.* Al nacer, el niño recibe luz y nombre; lo que se agradece es el niño.

### 14.6 Casamiento

```owee
gusha-rela
«me tu kefe-lore
tu me kefe-lore
suna gu duma»
rela-dure
```

*el matrimonio: «yo te cuido, tú me cuidas, como el agua que baja» / unión que dura.* El voto no promete amor eterno: promete cuidado y ceder (el agua baja, no sube).

### 14.7 Vejez y despedida

```owee
gule-nara-tera
lare gura
suma-gune
sone-nuse
suma mora
pu-reme
```

*la vejez: se recibe saber // la muerte: silencio / la vida existe / hasta la próxima.* Al morir una persona, no se dice nada: se calla, se afirma la vida y se dice `pu-reme`.

## 15. Modelos de textos

*Plantillas cortas para escribir cartas, ensayos y artículos en Owee. Se copia la forma y se cambia el contenido. Mismas reglas de siempre: palabras existentes, frases cortas, una sola marca de tiempo por texto. En los artículos sobre culturas y religiones reales se atribuye lo que cree cada comunidad («ellos piensan…») y no se afirma nada propio. Los nombres propios se escriben por el sonido.*

### 15.1 Carta de presentación

Forma: saludo, quién soy, qué sé hacer, qué deseo, despedida.

```owee
lena-fusu, galo-naro
me Lara
me mado-nara
me daro lare, me tase nume
tune daro bo, me galo pode
me tune naro bo mora nume
gura-lena, Lara
```

*Buenos días, equipo de ayuda. Yo soy Lara. Soy programadora. Sé trabajar y deseo aprender. En vuestro trabajo puedo ayudar. Deseo estar en vuestro grupo. Gracias, Lara.* La carta no pide: dice qué se puede dar (`galo pode`) y qué se desea.

### 15.2 Invitación

```owee
nosho-pedobo
me tune pedobo
Lara nosho bo, tune le mora ka
fame re lenapu mora
```

*Invitación de cumpleaños. Os invito. En el cumpleaños de Lara, ¿estaréis cerca? Habrá comida y canción.*

### 15.3 Ensayo breve: la amistad

Forma: tesis, razón, ejemplo, contraste, cierre.

```owee
reme
reme se kuma ba
kasu: reme bo, dune malo
me reme gura, me lena mude
balo reme no, nara lu mora
reme dare, kuma dare
```

*La amistad. La amistad es un hogar fuera de casa. Porque en la amistad el sentir es calma. Yo recibo amistad y estoy lleno de agrado. Pero sin amistad, la persona está lejos. Hacer amistad es hacer hogar.*

### 15.4 Artículo de ciencia: el ciclo del agua

Forma: título, un hecho por línea, el hecho final cierra el ciclo.

```owee
suna-kelo
sade suna fure pa dare
suna boga kuna to duma
kuna bo, suna luda dore
suna taro to gu duma
kelo gune no
```

*El ciclo del agua. El sol sube la temperatura del agua. El agua en forma de gas va hacia el cielo. En el cielo se forma agua líquida. El agua cae a la tierra. El ciclo no termina.*

### 15.5 Artículo de cultura: la epopeya de la India

Se atribuye cada creencia a quien la tiene (`rane rena`).

```owee
putubo-reka
Enedea saro bo, putubo-reka mora
putubo pe kuma-lu-duma
fagosu putubo gusha delo-lu-duma
putubo gusha pu-kelo-kera
rane rena: pelo-foma putubo galo
```

*La epopeya. En la comunidad de la India existe la epopeya. El héroe se alejó de su hogar. Un guerrero se llevó a su esposa. El héroe la rescata. Ellos piensan: el deber ayuda al héroe.* (`pe` marca el pasado una sola vez; el resto del relato queda en presente narrativo.)

### 15.6 Artículo de comercio: la seda

```owee
danufu-bume
Chena saro bo, danufu-bume dare
kume-kema ba duma
fese-nado-kuma bo, fese-nado-fedo fedo
kema-duma-mado kume pode
```

*La seda. En la comunidad de China se hace seda. La mercancía sale hacia afuera. En la aduana se paga el arancel. La logística hace posible el comercio.*

### 15.7 Artículo humanitario: la ayuda

```owee
nara-galo
so-kuma-nara galo moke
nume-galo-nara daro
so-fedo-pema galo pema
fedo-kopa, galo-kuma re fame kefe
galo-gura-nara suma mora
```

*La ayuda humanitaria. La persona sin hogar necesita ayuda. El voluntario trabaja. La donación da ayuda. Los fondos sostienen el albergue y la comida. La persona que recibe ayuda vive.*

### 15.8 Artículo de religión (descriptivo): los libros sagrados

Forma neutral: se dice lo que hacen y lo que creen, sin afirmar nada.

```owee
fonu-beka
Tora se fonu-beka
Bebelea se fonu-beka
rane rena: fonu-kema reka bo mora
fonu-naro lodu, fonu-fusu bo
rane fonu-kema-reka
```

*Los libros sagrados. La Torá es un libro sagrado. La Biblia es un libro sagrado. Ellos piensan: en ellos existe la palabra de su dios. La comunidad lee en los días sagrados. Ellos rezan.*
