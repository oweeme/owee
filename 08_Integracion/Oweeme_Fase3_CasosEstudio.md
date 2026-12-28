# Fase 3 — Casos de estudio (`caseDavid`, `casePega`, `caseMs`)

Propuesta de traducción al Owee para los namespaces de casos de estudio en
`web/app/i18n/es.ts` (oweeme.com). Sigue la metodología de Fase 1 y Fase 2:
traducción por **concepto**, no palabra por palabra; cada compuesto usado se
verificó con `grep -P "^palabra\t"` contra `lexico.tsv` / `lexico_ciencias.tsv`
antes de proponerlo, para descartar colisión con un significado ya existente.

Alcance deliberado: esta fase traduce lo **corto y visible** (eyebrow, title,
lead, claves de `facts`, título corto de cada `approach[i][0]`, títulos de
sección). Los párrafos largos (`problem[]`, el texto de cada `approach[i][1]`,
`role`, `stack`) se dejan en español — son prosa técnica/narrativa con mucho
matiz (ERP, SaaS, PWA, API REST, aislamiento multiempresa…) que el conlang
(~2500 palabras, gramática SOV simple, pensado para comunicación cotidiana)
no cubre sin forzar compuestos inventados. Es la misma decisión ya tomada en
Fase 2 para `home.why[i][1]` / `home.process[i][1]`.

Nombres propios (DavidRuizGil.com, PegaAquiLojas, MisterSofts, Vaztelo, Google)
y valores de `facts` que son datos duros (países, idiomas, números, PWA) no se
traducen: son datos, no prosa.

---

## caseDavid

| Clave | Español | Owee | Fuente |
|---|---|---|---|
| title | DavidRuizGil.com: una plataforma que su dueño administra solo | DavidRuizGil.com: rela-kuma, pase-nara bade-dare | `rela-kuma` sitio web (ya en Fase 1, footer.site); `pase-nara` dueño/propietario (Hogar y casa, lote 9); `bade-dare` gestionar/administrar (Interfaz, lote 27) |
| lead | Sitio bilingüe para un artista… que cualquier persona sin conocimientos técnicos pueda mantener | rela-kuma du-saro-reka, lena-dare-nara re. nara-fese bade-dare pode | `du-saro-reka` bilingüe (Negocio, L_IT); `lena-dare-nara` artista (Ciencia y sociedad, lote 3); `nara-fese` "cualquier persona" — aproximación con `nara` (persona) + `fese` (todo/cualquiera, ya en Fase 1 `common.all`=kema-fese; aquí se usa la raíz `fese` sola, misma familia) |
| facts.Tipo | Plataforma autogestionable con administrador propio | Mode | `mode` ya usado como "modo"/manera en Fase 1-2; se deja como clave corta genérica — **aproximación**, no cubre "autogestionable" |
| facts.Idiomas | Español e inglés | *(sin traducir — dato)* | — |
| facts.Objetivo clave | SEO completo | Gune-nume | `gune-nume` meta/objetivo (Trabajo, lote 21) — SEO queda sin traducir, jerga |
| facts.Diseño | Consultora Vaztelo | *(sin traducir — dato)* | `dore-soma` (diseño) existe pero aquí la columna es un dato (nombre), no prosa |
| approach[0][0] | Todo el contenido es administrable | Doke kema, bade-dare pode | `doke` dato(s) (raíz, Informática); `kema` todo (común); `bade-dare` gestionar |
| approach[1][0] | Bloques que se mueven y se personalizan | Fadu-kose no, nara-pase | **sin traducir con garantías** — "bloque de maquetación" no tiene equivalente limpio (`fadu-kose`=bloquear/cerrar con seguridad es un falso amigo); se deja en español: *Bloques que se mueven y se personalizan* |
| approach[2][0] | Administrador pensado para un usuario normal | Bade-dare, nara-kade-gade re | `bade-dare` gestionar; `nara-kade-gade` cuenta de usuario (Informática, lote 10) — aproximación, no dice "normal" |
| approach[3][0] | SEO al 100 % | SEO, kema | SEO sin traducir (jerga); `kema` todo/completo |
| approach[4][0] | Bilingüe de punta a punta | Du-saro-reka, kema | `du-saro-reka` bilingüe; `kema` todo |
| role | (párrafo) | *(sin traducir — español)* | prosa de rol, demasiado matiz |

Nota sobre approach[1][0]: `fadu-kose` es "bloquear" (cerrar con seguridad),
no "bloque de maquetación" — es un falso amigo por homonimia en español
("bloque" = pieza de diseño vs. "bloquear" = cerrar). Se descarta su uso aquí
y la fila queda en español.

---

## casePega

| Clave | Español | Owee | Fuente |
|---|---|---|---|
| title | PegaAquiLojas: tiendas y servicios online para varios negocios | PegaAquiLojas: kume-kuma, kume-daro pa re | `kume-kuma` tienda (Dinero y comercio, lote 2; ya reutilizada en Fase 2 `home.tools.text`); `kume-daro` negocio (Economía, lote 22); `pa` "más/varios" (ya en Fase 1 `nav.more`=pa) |
| lead | Plataforma multinegocio en Brasil donde cada negocio publica su catálogo… | kume-daro pa, Brasil-lu. kume-daro fese, doke-raga pema | "multinegocio" sin raíz propia → `kume-daro pa` (negocios, varios), aproximación; "catálogo" sin palabra propia → `doke-raga` lista de datos (Datos, Informática) como aproximación; "marketplace" se omite, sin equivalente |
| facts.Tipo | SaaS multinegocio con suscripciones | Fedo-sora | SaaS sin traducir (jerga); `fedo-sora` suscripción (Web, lote 24) cubre la parte de pago, no el modelo SaaS completo — aproximación parcial |
| facts.País | Brasil | *(sin traducir — dato)* | — |
| facts.Experiencia | Catálogo estilo marketplace | Doke-raga | aproximación: `doke-raga` lista/listar — pierde el matiz "estilo marketplace" |
| facts.Formato | Aplicación instalable (PWA) | Dopunu | `dopunu` aplicación (Tecnología, lote 20); "instalable (PWA)" sin traducir — jerga técnica |
| approach[0][0] | Administrador de múltiples negocios | Bade-dare, kume-daro pa | `bade-dare` gestionar; `kume-daro pa` negocios varios |
| approach[1][0] | Asignación de empleados | *(sin traducir — español)* | no hay palabra para "empleado"/"asignar" en el léxico revisado; forzar un compuesto nuevo aquí sería más ruido que claridad para un título de una sola fila — se deja en español |
| approach[2][0] | Catálogo tipo marketplace | Doke-raga | misma aproximación que facts.Experiencia |
| approach[3][0] | Suscripciones | Fedo-sora | ya citado |
| approach[4][0] | Aplicación instalable | Dopunu | ya citado |
| role | (párrafo) | *(sin traducir — español)* | prosa de rol |

---

## caseMs

| Clave | Español | Owee | Fuente |
|---|---|---|---|
| eyebrow | Caso de estudio | Gade-beka | **sin palabra exacta** — aproximación: `gade` (identidad/caso, raíz usada en `nara-kade-gade`) + `beka` (escrito) es forzado; se prefiere dejar **sin traducir**: *Caso de estudio* (mismo criterio que approach[1][0] de casePega: no inventar para evitar ruido) |
| title | MisterSofts: un ERP modular multiempresa | MisterSofts: mado-palo pa, daro-saro pa re | ERP sin traducir (jerga, es una sigla de producto); `mado-palo` módulo/componente (Programación, lote 24); `daro-saro` empresa (Economía, lote 3); `pa` varios/muchos |
| lead | Más de cinco años de desarrollo y mantenimiento… por módulos a empresas bolivianas | +5 sade-kelo, mado-palo-bo daro-saro re | `sade-kelo` año (ya en Fase 1 `common.perYear`); `mado-palo-bo` "por módulos" (sufijo `-bo` ya usado en Fase 1 `nav.estimate` contexts y en lexico para derivaciones locativas/distributivas); "bolivianas" se omite por brevedad de lead — dato de contexto, no imprescindible en la versión corta |
| facts.Tipo | ERP multiempresa por licencias de módulo | Pode-beka, mado-palo | `pode-beka` licencia (Interfaz, lote 5); `mado-palo` módulo; ERP sin traducir |
| facts.Trayectoria | +5 años en producción | +5 sade-kelo, dare-bema-lu | `sade-kelo` año; `dare-bema` producción (Energía, lote 22) + `-lu` "en/dentro" (ya en Fase 1 `nav.estimate`/footer, lugar) |
| facts.Módulos | Más de una docena | *(sin traducir — dato numérico aproximado)* | — |
| facts.Idiomas | Español, inglés y portugués | *(sin traducir — dato)* | — |
| problemTitle | El reto | Kare-no | **aproximación** — no existe "reto/desafío" en el léxico revisado; se reutiliza `kare-no` (ya en Fase 1 `common.error`="kare-no, error/incorrecto") en su sentido más amplio de "lo que falla/lo difícil" — señalado como aproximación con riesgo de confundirse con "error"; alternativa más segura es dejarlo en español. **Recomendación: dejar "El reto" en español** y no forzar esta reutilización ambigua. |
| approachTitle | Decisiones de diseño | Dore-soma, dese re | `dore-soma` diseño (Ingeniería, lote 22); `dese` decisión (Personas, familia y sociedad) |
| approach[0][0] | Una cadena clara de responsabilidades | Pelo, luma-salo | `pelo` responsabilidad/deber (Personas, familia y sociedad); `luma-salo` claro/visible (ya en Fase 1-2, `common.viewAll`) — pierde el matiz "cadena" |
| approach[1][0] | Módulos independientes | Mado-palo, kema-no | `mado-palo` módulo; "independientes" sin palabra propia → aproximación con `kema-no` (no-todo/separado), débil; **alternativa: dejar en español** si se prefiere precisión sobre cobertura |
| approach[2][0] | Aislamiento entre empresas | Daro-saro, kema-no | mismo problema que arriba: "aislamiento" no tiene palabra propia; aproximación floja. **Recomendación: dejar en español.** |
| approach[3][0] | Seguridad desde el diseño | Sena-fadu, dore-soma re | "seguridad" genérica no tiene palabra propia (solo compuestos específicos: `sena-fadu`=contraseña, `doke-kose`=cifrar); se usa `sena-fadu` como aproximación amplia de "seguridad", señalado — no es literal | 
| approach[4][0] | Pensado para que otros continúen | *(sin traducir — español)* | concepto demasiado abstracto para los recursos actuales sin forzar |
| approach[5][0] | Interfaz moderna y multilingüe | *(sin traducir — español)* | no hay palabra para "moderna" ni "multilingüe" genérico (solo `du-saro-reka`=bilingüe, de DOS idiomas, no sirve para "multilingüe" de tres) |
| roleTitle | Mi rol | *(sin traducir — español)* | no hay palabra para "rol" en el léxico revisado |
| stackTitle | Tecnologías | Feke-lare | `feke-lare` tecnología (Cultura, lote 3) |
| note | El código es privado. | Foma-beka, nara-pase | `foma-beka` código (Programación, lote 24); `nara-pase` personal/privado (Interfaz, lote 4) |
| back | Volver al portfolio | Pe-duma | `pe-duma` volver/atrás (ya en Fase 1, `common.back`) — pierde "al portfolio", aceptable por brevedad de botón |
| cta | Trabaja conmigo | Daro me re | idéntico a `nav.hire` ya aprobado en Fase 1 |
| read | Leer el caso de estudio | *(sin traducir — español)* | depende de "caso de estudio" (ver eyebrow, sin palabra propia) |

---

## Vocabulario nuevo — candidato a lote futuro

Ninguno de los huecos encontrados en esta fase es de uso cotidiano genérico
(son jerga de negocio/software muy específica: "reto/desafío", "rol",
"independiente", "aislamiento", "moderna", "multilingüe", "empleado",
"marketplace", "catálogo"). Antes de proponer compuestos nuevos para un lote,
conviene decidir si el conlang quiere cubrir este dominio técnico-empresarial
en profundidad o mantenerse en comunicación cotidiana — es una decisión de
alcance del proyecto Owee, no solo de esta traducción. Se deja fuera de esta
fase; no se proponen filas nuevas en `propuestas_it_loteNN.tsv`.

Única excepción que sí parece reutilizable fuera de este caso (aparece también
en el resto del sitio): **"reto/desafío"** — cubre una idea cotidiana común
("el reto de…", presente también en textos de marketing). Si se decide
ampliar, candidata a lote futuro, raíces sugeridas a verificar en su momento:
ninguna reutilización segura encontrada en este chequeo (se intentó `kare-no`
y colisiona semánticamente con "error"); requeriría una raíz nueva, no una
reutilización, y por tanto una revisión de colisión acústica completa aparte,
fuera del alcance de esta nota.

---

## Resumen de alcance

| Caso | En Owee | En español (deliberado) |
|---|---|---|
| caseDavid | title, lead, approach[0,2,3,4][0], facts (claves cortas donde hubo aproximación razonable) | approach[1][0] (falso amigo evitado), problem[], approach[i][1], role |
| casePega | title, lead, facts.Tipo/Experiencia/Formato, approach[0,2,3,4][0] | approach[1][0] ("empleados", sin palabra), problem[], approach[i][1], role |
| caseMs | title, lead, facts.Tipo/Trayectoria, approachTitle, approach[0][0] (parcial), stackTitle, note, back, cta | eyebrow, problemTitle, approach[1,2,4,5][0] (aproximaciones demasiado flojas o sin palabra), roleTitle, read, problem[], approach[i][1], role, stack |

En los tres casos, la prosa larga (`problem`, el segundo elemento de cada
`approach`, `role`, `stack`) queda en español: es donde vive casi toda la
jerga técnica (ERP, SaaS, PWA, API REST, aislamiento multiempresa, auditorías,
control de versiones) que el léxico actual no cubre sin inventar de más. Los
títulos cortos y los datos de encabezado sí pasan a Owee donde existe una
palabra real y sin colisión — en caseMs eso resultó en menos cobertura que en
los otros dos casos, porque su jerga (ERP, rol, aislamiento, independiente,
multilingüe) es la más densa de los tres.
