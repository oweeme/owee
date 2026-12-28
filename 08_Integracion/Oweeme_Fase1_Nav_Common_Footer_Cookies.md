# Fase 1 de oweeme.com en Owee: nav / common / footer / cookies (propuesta)

**Fecha:** 2026-12-28. Sigue a `Oweeme_Sitio_Analisis_de_Traduccion.md` y al lote 52 (ya aprobado). Traducción por
concepto, no palabra por palabra: cada entrada usa una palabra o compuesto cuya glosa ya contiene el sentido exacto,
tomado de `lexico.tsv`/`lexico_ciencias.tsv` (no se inventó nada acá). Formato: `clave → owee` + fuente entre paréntesis.
No es código todavía — es para que lo revises antes de que entre a `web/app/i18n/ow.ts`.

## nav

| Clave | Español | Owee | Fuente / nota |
|---|---|---|---|
| services | Servicios | `galo-mado` | galo(ayuda)+mado(?) — **a revisar**: no encontré "servicio" exacto, uso provisorio. |
| products | Herramientas | `feke` | herramienta, ya aprobada |
| learn | Aprende gratis | `tase fedo-no` | aprender + gratis (sin pago) |
| apps | Portfolio | `daro-kopa` | portafolio (lote 49) |
| pricing | Precios | `bado-bema` | precio, ya aprobada (Primer Diccionario) |
| recommended | Recomendados | `soma-pema` | recomendar/recomendación |
| articles | Blog | `tera-beka` | blog/diario |
| courses | Cursos | `tase-kopa` | **a revisar**: compongo tase(aprender)+kopa(contenedor); "curso" exacto no lo encontré como forma aparte de "course" en inglés.tsv |
| hire | Trabaja conmigo | `daro me re` | trabajo + yo + y (literal "trabajo, yo y...", a revisar — frase corta, no botón de acción) |
| about | Sobre mí | `me palo-doke` | yo + detalles |
| contact | Contacto | `reka-rela` | comunicación + conexión (compuesto nuevo liviano, **a revisar**: no es forma existente) |
| owee | Owee | `Owee` | nombre propio, sin traducir |
| estimate | Cotizar proyecto | `daro-soma bado-mede` | proyecto + cotizar/estimar |
| login | Entrar | `nado-bure` | acceso+abrir = iniciar sesión |
| dashboard | Mi panel | `me panel` | **a revisar**: "panel" ya es un préstamo técnico en el propio diccionario (panel→panel), no una raíz Owee |
| menu | Menú | `seta-nado` | conjunto + acceso (del glosario de interfaz) |
| more | Más | `pa` | operador escalar "más" |
| groupWork | Trabajo | `daro` | trabajo |
| groupLearn | Aprender | `tase` | aprender |
| groupAbout | Conocerme | `lare me` | conocer + yo |

**Ojo:** varias de `services`, `courses`, `hire`, `contact`, `dashboard` quedaron marcadas "a revisar" — son nombres de sección
de un sitio de software (no estaban en el léxico general ni en los lotes de negocio). No quise forzar un compuesto sin que
lo confirmes vos; son candidatas a un mini-lote 53 si preferís palabras más precisas en vez de estas aproximaciones.

## common

| Clave | Español | Owee | Fuente |
|---|---|---|---|
| loading | Cargando… | `doke gura te` | recibiendo datos ahora (Guía de frases, "Cargando") |
| save | Guardar | `mena-fena` | Guía de frases |
| saved | Guardado | `mena-fena gune-pe` | guardar + completado (regla 5 de la Guía) |
| saving | Guardando… | `mena-fena te` | guardar + ahora |
| cancel | Cancelar | `dese-no` | Guía de frases (revisión 0.2) |
| close | Cerrar | `kose` | Guía de frases |
| delete | Eliminar | `nuse-dare` | glosario de interfaz |
| edit | Editar | `telo-beka` | edición/editar |
| create | Crear | `dare` | hacer/producir/crear |
| add | Añadir | `dapa` | glosario de interfaz |
| back | Volver | `pe-duma` | Guía de frases ("Anterior") |
| next | Continuar | `pu-duma` | Guía de frases |
| send | Enviar | `pema` | dar/enviar |
| copy | Copiar | `dare-se` | glosario de interfaz |
| copied | ¡Copiado! | `dare-se gune-pe` | copiar + completado |
| search | Buscar | `kera-nume` | Guía de frases |
| retry | Reintentar | `kelo-pode-dare` | Guía de frases |
| open | Abrir | `bure` | Guía de frases |
| yes | Sí | `tare` | verdad/sí |
| no | No | `no` | negación |
| or | o | `lo` | conectiva "o" (marcada "sin uso en textos" en el diccionario — primera vez que se usaría en prosa real) |
| all | Todos | `kema-fese` | "todo" (Gramática 1.1) |
| active | Activo | `pode-tare` | activado/activo (con posibilidad) |
| inactive | Inactivo | `pode-no` | desactivado/inactivo (sin posibilidad) |
| none | Nada por aquí todavía | `kema-no te` | nada + ahora (simplificado; no hay forma para "todavía" como matiz aparte) |
| error | Algo salió mal. Inténtalo de nuevo. | `kare-no. kelo-pode-dare.` | error/fallo. + reintentar. (mensaje acortado, no literal) |
| confirmDelete | ¿Eliminar definitivamente? Esta acción no se puede deshacer. | `nuse-dare ka. pe-telo pode no.` | ¿Eliminar? + deshacer no es posible. (sin "definitivamente": esa palabra no existe todavía, ver nota) |
| unlimited | Ilimitado | `nufa` | infinito (reutilizada; no hay forma "ilimitado" aparte) |
| perMonth | /mes | `/mune-kelo` | mes (ciclo de la luna) |
| perYear | /año | `/sade-kelo` | año (ciclo del sol) |
| from | Desde | `de` | operador espacial "desde" |
| free | Gratis | `fedo-no` | sin pago |
| new | Nuevo | `tame` | nuevo |
| learnMore | Saber más | `pa doke` | más información (botón de la Guía) |
| viewAll | Ver todo | `luma-salo kema-fese` | ver + todo |
| theme | Tema | `dore-seta` | tema visual |
| themeLight | Claro | `salo-pa` | con más luz |
| themeDark | Oscuro | `salo-po` | con menos luz |
| themeSystem | Sistema | `sena-beka` | sistema (de escritura/operativo, ya reutilizada así en el léxico) |
| language | Idioma | `saro-reka` | idioma |
| switchLang | English / Español | *(sin cambio)* | este botón conmuta entre ES/EN; Owee no entra en ese conmutador (ver nota técnica abajo) |
| owee | en Owee | *(sin cambio)* | ya es una referencia al propio Owee, no hace falta traducirla |

**Huecos reales encontrados:** no existe todavía una palabra para **"definitivamente/permanente"** ni para el matiz
**"todavía" (aún)** separado de "ahora". Los usé de forma simplificada en vez de inventar sobre la marcha. Si querés,
los agrego como candidatas a un lote futuro.

## footer

| Clave | Español | Owee | Fuente |
|---|---|---|---|
| about | Estudio de software independiente. Diseño, construyo y mantengo sistemas... | *(no traducido en Fase 1)* | prosa larga de marketing → Fase 2, no Fase 1 |
| site | Sitio | `rela-kuma` | corregido tras Fase 2: ya existe aprobada ("sitio web", Redes y web) — la versión original de este documento tenía el orden invertido (`kuma-rela`), sin verificar. |
| work | Trabajo | `daro` | trabajo |
| open | Código abierto | `foma-beka-bure` | código abierto, ya existe tal cual |
| rights | Así como fluye el agua, debe fluir un proyecto. | *(ya existe)* | el footer YA tiene esto en Owee: ver `motto`/`mottoMeaning` abajo, no hace falta nada nuevo |
| motto | — | `suna duma, se daro-soma duma pelo` | ya está en `es.ts` (`footer.motto`), reusar tal cual — pero con **`daro-soma`** (proyecto) en vez de la palabra genérica que tenía antes, por si la corrigen |
| mottoMeaning | — | el agua fluye; así, el proyecto debe fluir | ya está en `es.ts`, sin cambios |
| wordOfDay | Palabra Owee | *(sin traducir, es metatexto sobre Owee mismo)* | queda igual |

## cookies

| Clave | Español | Owee | Fuente |
|---|---|---|---|
| title | Cookies | `Cookies` | préstamo técnico, sin traducir (como "backend"/"frontend" en la regla del sitio) |
| text | Usamos Google Analytics... ¿Aceptas sus cookies de estadísticas? Sin publicidad. | `doke-karo feke kade. nado-pode ka. saro-pema-no.` | intento simplificado: "herramienta de medir datos usamos. ¿permitís? sin publicidad." — **muy a revisar**, es la frase más forzada de todo el lote. |
| more | Más información | `pa doke` | reutilizada |
| accept | Aceptar | `dese-gura` | Guía de frases |
| reject | Rechazar | `gura-no` | Guía de frases |

## Nota técnica (no es parte de la traducción, para cuando se apruebe el contenido)

`Dict = typeof es` en `web/app/i18n/index.ts` obliga a que cualquier `ow.ts` tenga **todas** las ~1600 claves de
`es.ts`+`dash.es.ts`, no solo estas. Para no bloquear la Fase 1 con la Fase 4 (panel) sin empezar, lo más prolijo es
`ow.ts = { ...es, nav: {...}, common: {...}, footer: {...}, cookies: {...} }`: el resto queda en español hasta que
se traduzca, sin romper el tipo. `ow` quedaría como opción manual en el selector de idioma (no entra en el botón
ES/EN de `SiteHeader.tsx`, que es binario) — eso también es código, no decisión de idioma, así que lo dejo para
cuando apruebes el contenido de arriba.
