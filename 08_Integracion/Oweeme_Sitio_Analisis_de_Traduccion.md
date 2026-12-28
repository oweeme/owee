# Oweeme.com en Owee: análisis para una tercera traducción (ES / EN / OW)

**Fecha:** 2026-12-16. Documento de trabajo, no un plan cerrado: sirve para decidir qué traducir primero y qué palabras faltan antes de escribir nada. Se generó revisando el estado real de ambos proyectos (este repositorio y `oweeme/web`), no de memoria.

## 1. Pregunta que responde

¿Se puede tener oweeme.com en tres idiomas (ES / EN / OW) además de los dos actuales? **Sí, pero por partes.** El sitio ya está armado técnicamente para un tercer idioma (son solo dos diccionarios tipados y unas rutas por idioma); el límite real es cuánto vocabulario y gramática de Owee alcanza hoy para el *tipo* de texto que tiene cada parte del sitio.

## 2. Estado real de Owee (verificado en este repo, no estimado)

- **Léxico:** el Registro de Estado (`00_Registro_Maestro/Owee_Estado_y_Pendientes.md`, 2026-10-25) reporta **1 832 formas** (233 base + 1 599 por áreas), todas aprobadas o auditadas, 0 pendientes. Los datos en disco (`02_Diccionario/datos/`) muestran crecimiento posterior. Cobertura por dominio ya incluye **tecnología, internet, informática, interfaz, comercio y valor, derecho, economía, trabajo** — justo los campos que necesita un sitio de software y cotizaciones.
- **Gramática 1.1 (confirmada):** orden SOV, tiempo con una marca (`pe`/`te`/`pu`), negación, preguntas, posesión, cuantificadores, **comparación** (`pa`/`po`/`se`), **modalidad** (`pode` poder, `pelo` deber, `nume` querer, `moke` necesitar), **lógica y relaciones** (`re` y, `lo` o, `ke` si/condición, `balo` pero, `kasu` causa, `mode` manera), relativas, vocativo, demostrativos. Esto alcanza para redactar prosa con oraciones compuestas y condicionales, no solo frases sueltas de interfaz.
- **Ya hay precedente de traducir UI real:** `08_Integracion/Guia_Frases_Interfaz.md` tradujo 98 frases de interfaz (oweelinux, sitio, CLI) con una regla estricta: **una palabra solo se usa si su glosa ya contiene el sentido exacto; no se reinterpreta por contexto.** Esa misma disciplina aplica aquí.
- **Límite real:** el propio `Owee_Plan_de_Ampliacion.md` señala que una conversación cotidiana pide 800–1000 raíces y la lectura de textos generales, unas 2000; Owee ya está en ese rango, pero **sigue habiendo huecos puntuales** (modismos, frases hechas, matices de registro formal/informal) que van a aparecer recién al traducir prosa real de marketing.

## 3. Estado real de oweeme.com (verificado en `web/app/i18n`)

- `es.ts` (801 líneas) + `dash.es.ts` (887 líneas, el panel, se mezcla en `es.dash`) = el diccionario completo. `en.ts`/`dash.en.ts` son su espejo exacto: TypeScript falla la compilación si falta una clave (`Dict = typeof es`). Un tercer idioma `ow.ts` + `dash.ow.ts` tendría que cubrir **las mismas \~1600 claves**.
- El idioma de las páginas públicas se decide por la URL (`/` = ES, `/en/...` = EN); el panel y páginas sin idioma en la URL usan una preferencia guardada. Agregar `ow` implica decidir la URL (`/ow/...` es lo consistente) y si debe aparecer en el selector de idioma automático o ser solo una opción manual (recomendado: **manual**, un navegador nunca va a mandar `Accept-Language: ow`).
- **Legal aparte:** Términos y Privacidad **no** viven en `es.ts`, están en `web/app/content/legal.ts` (313 líneas), con una nota explícita de que el texto describe comportamiento real del sistema (verificación de email, PayPal, Cloudflare, servidor en Alemania, etc.) y hay que actualizarlo si ese comportamiento cambia.
- **El blog es contenido dinámico** (`meka_messages`/`user articles` en la base de datos, no en el diccionario): no se "traduce" como el resto, cada autor elige el idioma de cada artículo al escribirlo.
- Ya existe una pieza reutilizable para mostrar palabras Owee con su glifo y romanización: `web/app/components/brand/Owee.tsx` (`<Owee word="..." showRoman />`), usada hoy de forma decorativa (About, Meka). Cualquier traducción larga necesita decidir si el texto corrido se muestra romanizado (recomendado para legibilidad) o en Owee Script (con alternancia opcional, como ya hace ese componente para una palabra suelta).

## 4. Inventario de contenido, por bloque, con una recomendación cada uno

| Bloque | Dónde vive | Tamaño aprox. | Tipo de texto | Recomendación |
|---|---|---|---|---|
| Navegación, botones, mensajes comunes | `es.ts`: `nav`, `common`, `footer`, `cookies` | \~150 líneas | frases cortas | **Fase 1.** Mismo tipo de trabajo que `Guia_Frases_Interfaz.md`; se puede hacer ya con el léxico actual. |
| Home, Servicios, Precios, Sobre mí, Trabaja conmigo, Productos, Apps, Owee, Cursos, Cotizador, Contacto, Recomendados | `es.ts`: `home`, `services`, `pricing`, `about`, `hire`, `products`, `apps`, `owee`, `courses`, `estimate`, `contact`, `recommended` | \~700 líneas | prosa de marketing, oraciones compuestas | **Fase 2.** Necesita la gramática de lógica/comparación/modalidad ya confirmada; revisar huecos de vocabulario antes de escribir (sección 5). |
| Casos de estudio | `es.ts`: `caseDavid`, `casePega`, `caseMs` | \~70 líneas | narrativa más larga | **Fase 3.** Útil para probar la gramática en textos largos; bajo impacto si se retrasa. |
| Panel (dashboard) | `dash.es.ts` completo | 887 líneas | interfaz + microcopy interno | **Fase 4, baja prioridad.** Lo usan clientes ya logeados, que normalmente ya eligieron ES o EN; el valor de tenerlo en Owee es más simbólico que funcional. |
| Términos y Privacidad | `web/app/content/legal.ts` | 313 líneas | texto legal, vinculante | **No traducir como texto oficial por ahora.** Ver sección 6. |
| Blog / artículos | Contenido dinámico (BD) | variable | prosa libre de cada autor | **Fuera de alcance de esta traducción.** Quien escriba en Owee lo hace como un idioma más del selector del editor (`es` / `en` / `ow`), no como algo que yo traduzco a futuro. |
| Respuestas de Meka (asistente) | `services/core/meka_handlers.go` | — | generadas por IA | **No tocar aquí.** Meka ya cierra algunas respuestas con una palabra Owee (`[[owee:...]]`) tomada de un listado cerrado; ampliar eso es un cambio de prompt en oweeme, no de traducción de sitio. |

## 5. Antes de traducir una sola línea: auditar el vocabulario que falta

No conviene escribir prosa de marketing inventando palabras sobre la marcha (rompe la disciplina de `CONTRIBUTING.md`: una forma = un significado, revisado por el autor del idioma). El paso previo es juntar **una lista de términos propios de oweeme.com** y revisarlos contra el léxico actual antes de escribir nada. Candidatos que probablemente no tengan forma exacta todavía (a confirmar contra `02_Diccionario/datos/lexico.tsv` y `lexico_ciencias.tsv`):

- Negocio/SaaS: *suscripción, plan, cotización, factura, panel (de control), widget, token de acceso, backend/frontend (estos dos no deberían traducirse ni aparecer: regla de "no mencionar infraestructura" del sitio), colaborador, freelancer*
- Producto: *curso (en video), lección, certificado, progreso, reseña*
- Owee (el idioma, como tema de la página `/owee`): términos lingüísticos (*glifo, sílaba, raíz, conlang/idioma construido*)

Para cada término sin forma: usar el flujo ya existente (`CONTRIBUTING.md` → página "Crear palabras" → correo a hector@oweeme.com o *issue* de GitHub con la etiqueta `propuesta`) **antes** de usarlo en una traducción, igual que se hizo para depurar `Guia_Frases_Interfaz.md` en su revisión 0.2.

## 6. Por qué Términos y Privacidad quedan afuera (por ahora)

Son texto con efecto legal real (qué datos se guardan, qué puede reclamar un usuario). Traducirlos a un idioma que todavía crece y no tiene un cuerpo de precedentes de uso formal es un riesgo innecesario: una ambigüedad en Owee en ese texto no tiene el mismo respaldo que una ambigüedad en español o inglés. Dos salidas, a decidir más adelante y no ahora:

1. No ofrecer `/ow/terms` ni `/ow/privacy`; el selector de idioma cae a ES/EN para esas dos páginas únicamente.
2. Si se traducen más adelante por valor cultural/educativo, marcarlas explícitamente como **"versión no vinculante; el texto legal válido es la versión en español o inglés"**.

## 7. Orden de trabajo sugerido

1. **Auditoría de huecos de vocabulario** (sección 5) — antes que nada.
2. **Fase 1:** nav, common, footer, cookies.
3. **Fase 2:** páginas públicas de marketing, una por una (empezar por Home y Precios, que son las de más tráfico).
4. **Fase 3:** casos de estudio.
5. **Fase 4 (opcional, baja prioridad):** panel.
6. **Legal:** fuera de alcance salvo decisión explícita posterior.
7. Solo cuando haya contenido real para al menos la Fase 1 completa, volver a oweeme.com para la parte técnica (ver sección 8) — no tiene sentido construir la ruta `/ow` antes de tener texto que mostrar en ella.

## 8. Lo que falta del lado de oweeme.com (para cuando el texto esté listo)

Son cambios chicos y ya conocidos en ese repositorio, listados aquí solo para que no se pierdan de vista; no son parte de este documento de idioma:

- `Lang` pasa de `'es' | 'en'` a `'es' | 'en' | 'ow'`; nuevo `ow.ts` + `dash.ow.ts` con las mismas claves que `es.ts`.
- Ruta `/ow/...` con el mismo prerenderizado que `/en/...`; el selector de idioma no debe auto-detectar `ow` por `Accept-Language` (ningún navegador lo manda), solo ofrecerlo como opción manual.
- Entradas de sitemap y `hreflang` para las páginas que sí tengan versión Owee (no haría falta para `/terms` y `/privacy` si se excluyen).
- Nginx: mismo patrón de `Vary: Accept-Language, Cookie` que ya existe para `/en`.
- Decisión de presentación: romanizado por defecto con alternancia a Owee Script (reusar `<Owee showRoman />`), no todo el cuerpo del texto en glifos por defecto — más legible para quien no lee Owee Script todavía.

## 9. Referencias usadas para este análisis

- `00_Registro_Maestro/Owee_Estado_y_Pendientes.md` (2026-10-25)
- `00_Registro_Maestro/Owee_Registro_Maestro_Completo.md` (gramática, secciones 3–17)
- `00_Registro_Maestro/Owee_Plan_de_Ampliacion.md` (2026-10-12, límites de vocabulario)
- `08_Integracion/Guia_Frases_Interfaz.md` (precedente de traducción de UI)
- `CONTRIBUTING.md` (flujo de propuesta de palabras)
- `oweeme/web/app/i18n/{es,en,dash.es,dash.en}.ts`, `oweeme/web/app/i18n/index.ts`, `oweeme/web/app/content/legal.ts`, `oweeme/web/app/components/brand/Owee.tsx`
