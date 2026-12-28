# Fase 2 de oweeme.com en Owee: home / pricing (propuesta)

**Fecha:** 2026-12-28. Sigue a `Oweeme_Fase1_Nav_Common_Footer_Cookies.md` (aprobada) y al lote 52. Misma disciplina:
traducción por concepto, no palabra por palabra; cada forma verificada contra `lexico.tsv`/`lexico_ciencias.tsv`
antes de usarla (colisión exacta de cadena); nada inventado sobre la marcha — lo que falta queda marcado **a revisar**
o **candidata a lote 53**, no forzado. Es prosa de marketing, más larga que la Fase 1: la gramática confirmada
(SOV, un solo marcador de tiempo, posesión POSEEDOR+POSEÍDO, modificador después del nombre, comparación,
modalidad `pode/pelo/nume/moke`, lógica `re/lo/ke/balo`) alcanza para oraciones simples y compuestas cortas, pero
**no** para subordinación compleja, voz pasiva ni metáforas — esas frases se **simplifican primero** a una versión
corta y directa, marcada en la tabla, y esa versión simplificada es la que se traduce.
No es código todavía — es para que lo revises antes de que entre a `ow.ts`.

## home

| Clave | Español | Owee | Fuente / nota |
|---|---|---|---|
| badge | Arquitectura y desarrollo de software · Remoto | `dore-rela, mado-foma dare · lu daro` | arquitectura, software+crear · lejos+trabajo (remoto). Frase compuesta, no una sola forma. |
| title | Diseño y construyo sistemas de software que escalan con tu negocio. | `me dore-soma dare. mado-foma dare, kume-daro re gore-telo.` | simplificado a 2 oraciones: "Yo diseño [y] hago. Hago software, [y con el] negocio crece." "Sistemas" no tiene forma propia aparte de software/programa (`mado-foma`), se fusiona con ese concepto. |
| lead | Soy Héctor Martínez, arquitecto... | `me Hector Martinez, dore-nara. daro-lare, gore-pa (+12 sade-kelo), mado-foma kume-daro bo doke. lu daro, naro re daro-saro re: dore-soma to pado-pema to rude-kelo.` | muy simplificado: "Yo [soy] Héctor Martínez, arquitecto. Profesional, [con] más (+12 años), software [en] negocio dentro [de] datos [=producción]. Trabajo remoto, [con] grupos y empresas: desde diseño hasta lanzamiento hasta mantenimiento." **a revisar**: "llevando sistemas a producción" se perdió matiz, "producción" aquí usa `doke` (datos) de forma floja. |
| ctaHire | Cotizar mi proyecto | `me daro-soma bado-mede` | mi proyecto + cotizar (lote 49) |
| ctaTools | Trabaja conmigo | `daro me re` | igual que `nav.hire` (Fase 1), reutilizada |
| windowTitle | oweeme — estanque | *(sin cambio)* | ya es un nombre propio / metáfora visual del sitio (estanque de koi), no se traduce |
| proof.0 | +12 años en sistemas en producción | `+12 sade-kelo, mado-foma doke` | +12 años, software [en] datos/producción (mismo matiz flojo que `lead`) |
| proof.1 | Remoto · UTC−4, compatible con EE. UU. y Europa | `lu daro · UTC−4` | simplificado: se quita "compatible con EE.UU. y Europa" (nombres propios + concepto de "compatibilidad horaria" sin forma clara) — **a revisar**, posible candidata a lote 53 si se quiere completo |
| proof.2 | Entrega por etapas, el código es tuyo | `pema-lu dure-palo, tu foma-beka` | entrega + etapa (lote 49), tu código |

### home.hire

| Clave | Español | Owee | Fuente / nota |
|---|---|---|---|
| tag | Para empresas y emprendedores | `daro-saro re pado-nara` | empresa + fundador (lote 49). "Emprendedor" ≈ fundador, reutilizado. |
| title | Contrátame para tu proyecto | `me daro-pema, tu daro-soma` | contrátame (lote 49: "contratar/emplear"), tu proyecto |
| text | Webs, tiendas online, apps y sistemas a medida. Ves el avance en vivo, pagas por etapas y el código es tuyo. | `rela-kuma, kume-kuma, mado-foma. tu luma-salo tare-tera. tu fedo dure-palo. tu foma-beka.` | sitio web, tienda, software. Ves [en] tiempo real. Pagas [por] etapa. [Es] tu código. (oraciones cortas en vez de una larga con punto y coma) |
| points.0 | Estimado al instante y sin compromiso | `bado-mede sape-nufa, tare-dese no` | cotizar + instantáneo (lote 49), compromiso (lote 49) + no |
| points.1 | Portal de proyecto con tareas y avance | `daro-soma rela-kuma` | **a revisar**: "portal" no tiene forma propia; compongo proyecto+sitio-web (posesión: "sitio web del proyecto"), se pierde "con tareas y avance" |
| points.2 | Pagos por hito con PayPal | `fedo dure-pota, PayPal` | pago + hito (lote 49), PayPal sin traducir (nombre propio) |
| points.3 | Entrega del código y documentación | `foma-beka re fela-beka pema-lu` | código y documentación, entrega |
| cta | Cotizar en 3 minutos | `bado-mede, 3 mune-po` | cotizar + 3 [unidad corta de tiempo] — **a revisar**: no confirmé la forma exacta de "minuto" (uso provisoria `mune-po`, candidata a revisar/lote 53) |

### home.tools

| Clave | Español | Owee | Fuente / nota |
|---|---|---|---|
| tag | Para freelancers y pequeños equipos | `so-bade re daro-naro gore-po` | independiente (lote 49) + equipo de trabajo (ya aprobada) + pequeño |
| title | Usa las herramientas Oweeme | `Oweeme feke bure` | Oweeme + herramientas + usar/abrir (reutilizo `bure`, es lo más cercano a "usar" que encontré; **a revisar** si hay un verbo "usar" más preciso) |
| text | Formularios, chat para tu web, bandeja unificada... | `doke-gura-tabe, reka te rela-kuma, gura-kopa se. soma-dese re pado-fedo. daro-tabe.` | formulario, chat [en] tu sitio web, bandeja [una] igual. propuesta y anticipo. tablero [kanban]. (lista corta en vez de prosa) |
| points.0 | Se instala en cualquier web con una línea | `rela-kuma bo-fena` | sitio-web + incluir/insertar (Lote 27) |
| points.1 | Todo llega a una sola bandeja | `kema-fese gura-kopa bo` | todo + bandeja + dentro |
| points.2 | Propuestas que se aceptan y pagan online | `soma-dese dese-gura re fedo` | propuesta + aceptar + pagar |
| points.3 | Plan gratuito para siempre | `fedo-no, tera-fese` | gratis + siempre (ya aprobada, "Gramática 1.1") |
| cta | Crear cuenta gratis | `nara-kade-gade dare, fedo-no` | cuenta de usuario (ya aprobada) + crear + gratis |

### home.why

| # | Español (título) | Owee | Nota |
|---|---|---|---|
| 1 | Avance visible | `luma-salo nado-tare` | ver + disponible/visible (reutilizo `nado-tare` de "actualización disponible", concepto "accesible a la vista") — **a revisar** |
| 2 | Pagas por etapas | `fedo dure-palo` | pago + etapa |
| 3 | Hablas con quien lo construye | `reka dore-nara re` | hablas + arquitecto/diseñador (simplifico "quien lo construye" a "el arquitecto") |
| 4 | El código es tuyo | `tu foma-beka` | tu código |
| 5 | Sin jerga técnica | `feke-reka no` | jerga técnica (lote 49) + no |
| 6 | Soporte después | `pu galo` | futuro + ayuda (simplifico "soporte" a "ayuda", no encontré forma de "soporte técnico" aparte) |

Los textos largos de cada tarjeta (`why[i][1]`) no se tradujeron en este borrador — son explicaciones de 1-2
oraciones con matices (intermediarios, dependencia forzada, etc.) que conviene revisar título por título primero.

### home.process

| # | Español (título) | Owee |
|---|---|---|
| 1 | Descubrir | `kera-nume` (reutilizada: "buscar", concepto más cercano a "indagar" que encontré) — **a revisar** |
| 2 | Diseñar | `dore-soma` |
| 3 | Construir | `dare` |
| 4 | Probar | `kare-mede` |
| 5 | Entregar | `pema-lu` |

(Igual que `why`, los textos largos quedan para una siguiente pasada.)

### home — resto de títulos/leads cortos

| Clave | Español | Owee | Nota |
|---|---|---|---|
| pathsTitle | Dos formas de trabajar conmigo | `du mode, me daro` | dos + manera + mi trabajo |
| whyTitle | Por qué contratar a Oweeme | `kasu, Oweeme daro-pema` | causa/por qué + contratar Oweeme |
| processTitle | Así se construye tu proyecto | `mode, tu daro-soma dare` | manera + tu proyecto + hacer |
| productsTitle | Herramientas para captar, vender y entregar | `feke: nara-daro, kume, pema-lu` | herramientas: [captar clientes ~] trabajador, intercambio/vender, entregar — **a revisar**, "captar" no tiene forma clara |
| appsTitle | Sistemas que ya funcionan en producción | `mado-foma, doke bo mado-dare` | software, [en] producción [ya] ejecutándose — floja, mismo matiz de "producción" que arriba |
| oweeTitle | Este sitio habla Owee | `rela-kuma Owee reka` | sitio web + Owee + comunicar/hablar |
| oweeText | Owee es un idioma que estoy construyendo... | `Owee, me saro-reka-dare. seta-nado sena-nara Owee-bo.` | Owee [es mi] idioma construido (lote 52). [Los] nombres de menú [están] en Owee. — muy simplificado, se pierde "pasa el cursor sobre los glifos" |
| oweeCta | Conocer Owee | `Owee lare` | Owee + conocer |
| pricingTitle | Precios claros | `bado-bema tare` | precio + verdadero/claro (reutilizo `tare`, no hay forma exacta de "claro" en sentido de "transparente") |
| finalTitle | ¿Tienes una idea? Hagámosla realidad. | `tu soma ka? me dare.` | ¿tienes idea? [yo] [la] hago. (simplificado al extremo, se pierde "hagámosla" en plural inclusivo — Owee no tiene esa forma) |
| finalText | Cuéntame qué necesitas... | `me reka, tu moke kema.` | dime, tu necesidad/qué-necesitas |

## pricing

| Clave | Español | Owee | Nota |
|---|---|---|---|
| title | Precios simples y honestos | `bado-bema so-dema re tare` | precio + sin-complejidad (simple, de `dema-bema`=complejidad) + verdadero/honesto |
| lead | Empieza gratis... | `fedo-no pado. feke tu meka-gura dare pu, tu fedo.` | empieza gratis. [cuando] herramienta [te] da clientes, [entonces] pagas. — muy simplificado |
| monthly | Mensual | `mune-kelo` | **a revisar**: reutilizo el sustantivo "mes" como etiqueta de pestaña (no hay forma adjetiva "mensual" aparte) |
| yearly | Anual | `sade-kelo` | igual, reutilizo "año" |
| save | 2 meses gratis | `2 mune-kelo fedo-no` | 2 meses gratis |
| billedYearly | US${total} al año | `US${total} / sade-kelo` | igual que `perYear` de Fase 1 |
| prepaid | Pago único con PayPal... | `fedo be, PayPal. so pu-telo.` | pago uno/único, PayPal. sin repetir/sin futuro-revertir (simplifico "sin renovación automática" a "sin repetir") |
| recommended | Recomendado | `soma-pema` | recomendar, reutilizada |
| current | Tu plan actual | `tu te-dore` | tu + estado/actual (ya aprobada) |
| choose | Elegir {plan} | `{plan} dese-kera` | elegir/seleccionar, ya aprobada |
| startFree | Empezar gratis | `pado fedo-no` | empezar + gratis |
| plans.free | Para probar el flujo completo con clientes reales. | `kare-mede, meka-gura tare` | probar + cliente real |
| plans.starter | Para freelancers que ya reciben clientes. | `so-bade, meka-gura gura` | independiente + cliente + recibir |
| plans.pro | Para equipos y negocios en crecimiento. | `daro-naro re kume-daro gore-telo` | equipo + negocio + crecer/escalar (ya reutilizada arriba) |
| plans.owner | Tu propia cuenta: todo ilimitado. | `tu nara-kade-gade: kema-fese nufa` | tu cuenta + todo + ilimitado/infinito |
| servicesTitle | Proyectos a medida | `daro-soma gade-dare` | proyecto + personalizar (ya aprobada, Lote 27) |
| servicesLead | Si necesitas que lo construya yo... | `ke tu moke me dare ka, bado-bema ro.` | si [tú] necesitas [que] yo haga, [este es el] precio de referencia — **a revisar**, "de referencia" se simplifica |
| servicesCta | Calcular estimado exacto | `bado-mede mado-dare` | cotizar + calcular/ejecutar (`mado-dare`, reutilizo "ejecutar" para "calcular", no encontré forma exacta de "calcular") |
| faqTitle | Dudas frecuentes | `ka-reka pa-fere` | pregunta (ya aprobada) + usualmente/a menudo (lote 49) |
| paypalError | El pago no se completó... | `fedo gune-pe no. fedo-bema no. kelo-pode-dare.` | pago + completado + no. cobro + no. reintentar. |

### pricing.features (lista corta, por línea)

| Clave | Español | Owee | Nota |
|---|---|---|---|
| widgets | {n} widget(s) de contacto y chat | `{n} feke-gore-po` | widget (lote 52) |
| forms | {n} formulario(s) | `{n} doke-gura-tabe` | formulario, ya aprobada |
| entries | {n} respuestas al mes | `{n} reka-gura /mune-kelo` | respuesta (comunicación recibida) + /mes |
| maps | {n} mapa(s) de negocio | `{n} kore-sena` | mapa, ya aprobada |
| locations | Hasta {n} lugares por mapa | `kore-sena bo, {n} kore` | dentro del mapa, {n} lugares |
| workspaces | {n} espacio(s) de trabajo | `{n} daro-kuma` | **a revisar**: compongo trabajo+casa/espacio, no encontré "espacio de trabajo" ya hecho |
| unlimitedWidgets | Widgets y chat ilimitados | `feke-gore-po nufa` | widget + ilimitado |
| unlimitedForms | Formularios ilimitados | `doke-gura-tabe nufa` | |
| unlimitedEntries | Respuestas ilimitadas | `reka-gura nufa` | |
| unlimitedMaps | Mapas ilimitados | `kore-sena nufa` | |
| unlimitedWorkspaces | Espacios de trabajo ilimitados | `daro-kuma nufa` | |
| quotes | Propuestas con anticipo PayPal | `soma-dese, pado-fedo PayPal` | propuesta + anticipo (lote 49) |
| invoices | {n} facturas al mes | `{n} kume-beka /mune-kelo` | factura (ya aprobada) |
| unlimitedInvoices | Facturas ilimitadas | `kume-beka nufa` | |
| time | Registro de horas | `tera telo-tera-mena` | tiempo + registro (ya aprobada, "registro del sistema") |
| finance | Finanzas: ingresos, gastos y cobros | `bado-feke: gura, fedo, fedo-bema` | dinero: recibir, pagar, cobrar — **a revisar**, "cobro" compuesto de forma floja |
| projects | Portal de proyectos (kanban) | `daro-soma rela-kuma, daro-tabe` | mismo "portal" aproximado + kanban (ya aprobada) |
| branding | Sin la marca Oweeme | `Oweeme sena-gore-po no` | sin ícono/marca de Oweeme (reutilizo `sena-gore-po`=icono, no hay forma de "marca" comercial aparte) — **a revisar** |
| inbox | Bandeja unificada | `gura-kopa se` | bandeja + única/igual |

### pricing.faq (preguntas cortas)

| # | Español | Owee |
|---|---|---|
| 1 | ¿Necesito tarjeta para empezar? | `me pado-feke moke ka` — **a revisar**: "tarjeta" (de crédito) no tiene forma propia, compuse herramienta+dinero de forma floja |
| 2 | ¿Cómo pago? | `me fedo, ka-mode ka` |
| 3 | ¿Qué pasa cuando vence? | `gune-tera te, kema ka` (plazo+ahora, ¿qué?) |
| 4 | ¿Puedo cambiar de plan? | `me telo pode ka` |

## Huecos nuevos encontrados (más allá de los ya conocidos de Fase 1)

1. **"portal" (de proyecto)** — no existe como forma propia; usé "sitio web del proyecto" (`daro-soma rela-kuma`) de forma aproximada en varios lugares. Candidato fuerte a lote 53.
2. **"minuto"** (unidad de tiempo corta, para "Cotizar en 3 minutos") — no confirmé su forma exacta, usé `mune-po` de forma provisoria.
3. **"calcular"** — no encontré una forma distinta de "ejecutar" (`mado-dare`); lo reutilicé pero no es preciso.
4. **"marca" (comercial, branding)** — solo existe `sena-gore-po` (ícono), que no es lo mismo.
5. **"tarjeta" (de crédito/débito)** y **"portal/plataforma web genérica"** (distinta de "sitio web" `rela-kuma`) también quedaron sin forma clara.

También noté una corrección a la Fase 1 ya aprobada: `footer.site` debería ser `rela-kuma` (sitio web, ya aprobada,
"Redes y web") en vez de `kuma-rela` que yo había compuesto sin verificar bien el orden — lo marco acá para que se
corrija quando se toque `ow.ts`.

## Resumen

- **home**: ~35 claves de texto corto/título traducidas con confianza razonable; 2 bloques largos (`why[i][1]`,
  `process[i][1]`, los textos explicativos de cada tarjeta) quedaron sin traducir en este borrador — son prosa de
  2-3 oraciones con matices que conviene revisar aparte, no por apuro sino porque settings tan descriptivos point a
  tener ya mismo un machete de simplificación previo página por página.
- **pricing**: ~40 claves, casi todas cortas (botones, nombres de plan, features de una línea) — más fácil que
  `home`, porque esta sección es naturalmente telegráfica incluso en español.
- **"A revisar" explícito**: 14 entradas en total (contadas arriba). **Huecos genuinamente nuevos**: 5 (listados
  arriba), todos candidatos a un futuro lote 53 junto con los ya pendientes de Fase 1 (servicios, curso, contacto,
  "sitio" — este último ya resuelto acá, panel, "definitivamente").
- **Recomendación**: `pricing` está lo bastante sólido para pasar a código en cuanto se aprueben los "a revisar"
  puntuales. `home` recomendaría aprobarlo por partes: los títulos/CTAs cortos ya (son la mayoría del archivo),
  y dejar los textos largos de `why`/`process` para una pasada dedicada aparte, en vez de bloquear toda la sección
  por esos 11 párrafos.
