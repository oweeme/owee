# Lote 24 — informática y sistema (propuesta, pendiente de aprobación)

**132 compuestos nuevos** (cero raíces nuevas) y **24 glosas ampliadas** (sin crear sinónimos). Salen de la medición de `cobertura_it.py` y `08_Integracion/escritorio/cobertura_interfaz.py`: son las palabras atómicas más usadas en menús, ajustes y consola que faltaban. Estado: **VERIFICADA** (pasó `analizar_it.py`: fonología, partes existentes, sin formas ni significados repetidos). Para pasar a **APROBADA** las revisa el autor y entran en `aprobadas.txt`.

## Método

- Se compone con raíces existentes (cabeza + modificador: `fese-loka` borde = línea del límite). Las frases («archivo oculto», «modo oscuro») **no son palabras**: se forman con espacio.
- Contexto sin choques: el mismo texto inglés puede traducirse a formas distintas con `msgctxt` (`Mouse` = `pose-feke`; `Mouse` con contexto «animal» = `batupu`). El sentido por defecto va sin contexto.
- Las glosas ampliadas (`borrar / eliminar`, `copiar / duplicar`, `memoria rápida / caché`…) añaden alias a formas que ya existían; no se tocó ninguna raíz estable.

## Resultado de la medición

| Medida | Antes | Después |
|---|---|---|
| Conceptos de TI con palabra (lista de 1035) | 26 % | **38 %** (55 % con compuestos definidos) |
| Palabras de la interfaz real con forma (apariciones) | 49,2 % | **57,1 %** |
| Palabras que faltan para llegar al 80 % | ≈ 1 114 | **≈ 904** |

## Pendiente de este lote

- Aprobación por el autor (`aprobadas.txt`).
- Audio de las 132 formas nuevas (`verificar_todo.py` lo exige): se genera con la voz femenina neutra elegida (B14 de oweeapp).
- Glifos: comprobar con `fontTools` instalado (venv de `requirements.txt`).

## Palabras

### Estados

| Owee | Significado | Inglés |
|---|---|---|
| `luma-no` | oculto (no percibido) | hidden |
| `dure-po` | temporal (de poca duración) | temporary |
| `saro-pase` | público (de la comunidad) | public |
| `maku-dare` | manual (hecho a mano) | manual |
| `rela-no` | desconectado (sin unión) | disconnected |
| `rela-mora` | conectado (la unión existe) | connected |
| `nado-tare` | disponible (acceso real) | available |
| `moke-tare` | obligatorio (necesidad real) | required |
| `moke-no` | opcional (sin necesidad) | optional |
| `fese-dare` | completar (hacer completo) | complete |
| `pado-lare` | básico (saber de comienzo) | basic |

### Procesos

| Owee | Significado | Inglés |
|---|---|---|
| `galo-mado` | servicio (proceso que ayuda) | service |
| `sena-pema` | señal (signo que se envía) | signal |
| `gu-mado` | demonio (proceso de fondo) | daemon |
| `tera-daro` | tarea programada (trabajo del tiempo) | scheduled task |

### Programación

| Owee | Significado | Inglés |
|---|---|---|
| `mado-palo` | módulo (parte del programa) | module |
| `mado-lodu` | intérprete (proceso de lectura) | interpreter |
| `bomo-feke` | depurador (herramienta del bug) | debugger |
| `cho-be-seta` | byte (conjunto de bits) | byte |
| `mado-sena` | operador (signo de cálculo) | operator |
| `bado-pema` | asignación (poner un valor) | assignment |
| `lafe-pa-dare` | optimizar (hacer mejor) | optimize |
| `moke-rela` | dependencia (unión por necesidad) | dependency |
| `mado-dare-pode` | ejecutable (programa que puede ejecutarse) | executable |

### Diseño

| Owee | Significado | Inglés |
|---|---|---|
| `fese-loka` | borde (línea del límite) | border |
| `fese-sapa` | margen (espacio del límite) | margin |
| `kasu-reda` | efecto (resultado de una causa) | effect |
| `tabe-sora` | capa (superficies en secuencia) | layer |
| `lobe-dore` | máscara (cubierta con forma) | mask |
| `salo-sora` | degradado (secuencia de luz) | gradient |
| `mude-dare` | relleno / rellenar (hacer lleno) | fill |
| `loka-beka` | trazo (línea de escritura) | stroke |
| `loka-kade` | pincel (usar la línea) | brush |
| `dore-sora` | patrón (formas en secuencia) | pattern |
| `lobe-lafe` | opacidad (cualidad de cubrir) | opacity |
| `salo-bure` | transparencia (luz abierta) | transparency |
| `salo-lafe-feke` | paleta (herramienta de colores) | palette |

### Edición

| Owee | Significado | Inglés |
|---|---|---|
| `dore-mode` | formato (manera de la forma) | format |
| `beka-palo` | letra (signo de escritura; carácter de texto) | letter / character |
| `beka-kema` | documento (objeto de escritura) | document |

### Cuentas

| Owee | Significado | Inglés |
|---|---|---|
| `gade-seta` | perfil (conjunto de identidad) | profile |

### Interfaz

| Owee | Significado | Inglés |
|---|---|---|
| `luma-dore` | vista (forma de percibir) | view |
| `feke-seta` | barra de herramientas (conjunto de herramientas) | toolbar |
| `daro-seta` | barra de tareas (conjunto de tareas) | taskbar |
| `dure-loka` | barra de progreso (línea de duración) | progress bar |
| `tabe-kopa` | panel (superficie contenedora) | panel |
| `beka-pose` | cursor de texto (posición de escritura) | text cursor |
| `du-tada` | doble clic (dos toques) | double click |
| `le-dare` | acercar (hacer cerca) | zoom in |
| `lu-dare` | alejar (hacer lejos) | zoom out |
| `kare-kopa` | casilla de verificación (contenedor de lo correcto) | checkbox |
| `kera-meka` | buscador (máquina de buscar) | search engine |
| `lena-seta` | favoritos (conjunto de lo agradable) | favorites |
| `maku-tada` | tecla (contacto de mano) | key (keyboard) |
| `beka-gore-pa` | mayúscula (escritura grande) | uppercase |
| `beka-gore-po` | minúscula (escritura pequeña) | lowercase |
| `pota-bema` | resolución (cantidad de puntos) | resolution |
| `nado-lafe` | accesibilidad (calidad del acceso) | accessibility |
| `dore-duma` | animación (movimiento de formas) | animation |
| `gore-pa-feke` | lupa (herramienta de ampliar) | magnifier |
| `kare-dare` | ajustar / ajuste (hacer correcto) | adjust |
| `paku-no` | ignorar (sin atención) | ignore |

### Multimedia

| Owee | Significado | Inglés |
|---|---|---|
| `pota-salo` | píxel (punto de luz) | pixel |
| `dure-kose` | pausar / pausa (cerrar la duración) | pause |
| `duma-pado` | reproducir (iniciar el movimiento) | play |
| `mena-gura` | grabar (recibir en la memoria) | record |
| `dune-sena` | emoji (signo del sentir) | emoji |
| `sone-sora` | pista de audio (secuencia de sonido) | audio track |
| `paku-fena` | enfocar (poner atención) | focus |
| `reka-lodu` | subtítulos (lectura de lo dicho) | subtitles |

### Seguridad

| Owee | Significado | Inglés |
|---|---|---|
| `kose-sena` | clave (signo de cierre) | key (cryptographic) |
| `nado-dese` | autorización (decisión de acceso) | authorization |
| `fadu-po` | vulnerabilidad (poca seguridad) | vulnerability |
| `bosa-faro` | ataque (rotura con fuerza) | attack |
| `saku-pu` | amenaza (peligro futuro) | threat |
| `ba-nara` | intruso (persona de fuera) | intruder |

### Sistema

| Owee | Significado | Inglés |
|---|---|---|
| `sule-pa` | hibernar (dormir más) | hibernate |
| `rude-mado` | parche (reparación de programa) | patch |
| `nate-kore` | zona horaria (lugar de la hora) | time zone |
| `rude-kelo` | mantenimiento (reparación cíclica) | maintenance |
| `meka-dore` | máquina virtual (máquina hecha de programa) | virtual machine |

### Archivos

| Owee | Significado | Inglés |
|---|---|---|
| `kopa-dore` | extensión de archivo (forma del contenedor) | file extension |
| `mena-palo` | partición (parte de la memoria) | partition |
| `nado-fena` | montar (poner el acceso) | mount |
| `nado-gune` | desmontar (fin del acceso) | unmount |
| `dore-fena` | formatear (poner forma) | format (a disk) |
| `doke-gade` | metadatos (datos de la identidad) | metadata |
| `tera-gogu` | instantánea (fotografía del tiempo) | snapshot |
| `fese-bema` | cuota (límite de cantidad) | quota |

### Consola

| Owee | Significado | Inglés |
|---|---|---|
| `funa-doke` | parámetro / argumento (datos de la función) | parameter / argument |
| `tora-fena` | redirigir (poner dirección) | redirect |
| `sena-gade` | alias (signo de identidad) | alias |
| `meka-mude` | autocompletar (la máquina llena) | autocomplete |
| `fela-beka` | documentación (escritura que enseña; manual de instrucciones) | documentation |
| `delo-ba` | extraer / expulsar (tomar hacia fuera) | extract / eject |
| `kelo-fena` | repetir / iterar (poner en ciclo) | repeat / iterate |
| `fese-dure` | tiempo límite (límite de duración) | timeout |

### Paquetes

| Owee | Significado | Inglés |
|---|---|---|
| `fena-feke` | instalador (herramienta de poner) | installer |
| `mado-kema` | paquete de programa (objeto de programa) | software package |
| `pa-mado` | complemento (más programa) | add-on |

### Red

| Owee | Significado | Inglés |
|---|---|---|
| `reka-dure` | latencia (duración de la comunicación) | latency |
| `sora-reka` | transmitir / transmisión (comunicación en movimiento) | stream / transmission |
| `doke-duma` | transferencia de datos (movimiento de datos) | data transfer |

### Correo

| Owee | Significado | Inglés |
|---|---|---|
| `gura-kopa` | bandeja de entrada (contenedor de lo recibido) | inbox |
| `pema-kopa` | bandeja de salida (contenedor de lo enviado) | outbox |
| `reka-dabo` | correo no deseado (comunicación sucia) | spam |

### Hardware

| Owee | Significado | Inglés |
|---|---|---|
| `doma-tabe` | placa base (superficie del centro) | motherboard |
| `salo-gura-meka` | escáner (máquina que recibe luz) | scanner |
| `salo-pema-meka` | proyector (máquina que da luz) | projector |
| `futege-feke` | mando de juego (herramienta del juego) | game controller |
| `ba-meka` | periférico (máquina de fuera) | peripheral |

### Web

| Owee | Significado | Inglés |
|---|---|---|
| `fedo-sora` | suscripción (pagos en secuencia) | subscription |
| `saro-tabe` | foro (superficie de la comunidad) | forum |
| `mena-pose` | marcador (posición en la memoria) | bookmark |
| `tora-duma` | tendencia (dirección del movimiento) | trend |
| `mado-tabe` | plataforma (superficie de programa) | platform |

### IA

| Owee | Significado | Inglés |
|---|---|---|
| `dore-lare` | modelo (forma del saber) | model |
| `meka-galo` | asistente virtual (máquina que ayuda) | virtual assistant |
| `lare-gade` | reconocimiento (conocer la identidad) | recognition |
| `lare-pu` | predicción (saber del futuro) | prediction |
| `fena-seta` | clasificar / clasificación (poner en conjuntos) | classify / classification |
| `reka-galo` | sugerencia (comunicación de ayuda) | suggestion |

### Móviles

| Owee | Significado | Inglés |
|---|---|---|
| `maku-reka` | gesto (comunicación de mano) | gesture |
| `tada-duma` | deslizar (contacto en movimiento) | swipe |
| `kelo-duma` | vibración / vibrar (ciclo de movimiento) | vibration |
| `shuse-sone` | tono de llamada (sonido de llamada) | ringtone |
| `shuse-gura` | contestar (recibir la llamada) | answer (a call) |
| `gura-no` | rechazar (no recibir) | reject |

### Administración

| Owee | Significado | Inglés |
|---|---|---|
| `paku-mede` | monitoreo (medir la atención) | monitoring |
| `mede-doke` | métrica (datos medidos) | metric |

### Datos

| Owee | Significado | Inglés |
|---|---|---|
| `ka-doke` | consulta (pregunta de datos) | query |
| `fese-sena` | separador (signo del límite) | separator |
