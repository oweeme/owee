#!/usr/bin/env python3
"""Cobertura del léxico Owee para informática / TI y sistema operativo (oweelinux).

Lista de trabajo de ~900 conceptos en 19 áreas: comandos de consola, archivos, procesos, usuarios y seguridad, paquetes,
red, hardware, interfaz de escritorio, aplicaciones, edición, programación, datos, web y nube, multimedia, IA,
móviles, administración de servidores, mensajes del sistema y siglas. No es una norma: sirve para medir y priorizar.

Estados de cada concepto:
  hay        una palabra Owee lo tiene como uno de sus significados (misma regla que cobertura_dominios.py)
  componible concepto de varias palabras cuyas partes ya existen (se puede formar un compuesto, falta decidirlo)
  falta      ni palabra ni partes completas

Meta del proyecto: hay >= 80 %.  (Las siglas se miden aparte: necesitan una regla de préstamo, no palabras nuevas.)

    python3 cobertura_it.py             resumen por área y lista de lo que falta
    python3 cobertura_it.py --md        escribe cobertura_it.md con todo el detalle
    python3 cobertura_it.py --falta     solo la lista de lo que falta, un concepto por línea"""
import pathlib, re, sys
aqui = pathlib.Path(__file__).resolve().parent

# Cada área: conceptos separados por «;». Se escriben como los diría un usuario de un sistema operativo en español.
AREAS = {
 "Consola y comandos": "listar; copiar; mover; renombrar; borrar; eliminar; crear carpeta; buscar texto; filtrar; ordenar; contar; comparar; comprimir; descomprimir; "
  "enlace simbólico; propietario; ejecutar; directorio actual; directorio personal; raíz del sistema; ruta absoluta; ruta relativa; comodín; redirigir; tubería; "
  "variable de entorno; alias; historial de comandos; autocompletar; salir; limpiar pantalla; ayuda; manual; argumento; opción; entrada estándar; salida estándar; "
  "error estándar; código de salida; script; intérprete de comandos; terminal; comando; consola; aviso de comandos; superusuario; ver contenido; editar; "
  "concatenar; cabecera; cola de archivo; ancho de línea; expresión regular; sustituir; extraer; unir; dividir; programar tarea; repetir comando; tiempo de espera; "
  "ejecución en segundo plano; primer plano; interrumpir; terminar proceso; reanudar; sesión de terminal; ventana de terminal; copiar y pegar en terminal",
 "Archivos y almacenamiento": "archivo; carpeta; ruta; extensión; nombre de archivo; tamaño; fecha de modificación; partición; disco; montar; desmontar; formatear; "
  "sistema de archivos; papelera; archivo oculto; archivo temporal; atajo; metadatos; lectura; escritura; solo lectura; archivo de texto; archivo binario; "
  "archivo de configuración; registro; espacio libre; espacio usado; unidad; disco duro; memoria USB; tarjeta de memoria; disco externo; copia de seguridad; "
  "restaurar; recuperar archivo; archivo dañado; archivo comprimido; propiedades; permisos de archivo; abrir con; ordenar por nombre; buscar archivo; "
  "arrastrar archivo; vaciar papelera; duplicar; árbol de carpetas; carpeta compartida; unidad de red; instantánea; cuota de disco",
 "Procesos y sistema": "proceso; hilo; servicio; demonio; tarea programada; segundo plano; matar proceso; señal; prioridad; memoria; intercambio; procesador; carga del sistema; "
  "uso de memoria; uso de procesador; arranque; gestor de arranque; núcleo; módulo del núcleo; controlador; iniciar sesión; cerrar sesión; apagar; reiniciar; "
  "suspender; hibernar; modo seguro; modo de recuperación; actualización del sistema; versión; parche; registro del sistema; error; advertencia; fallo del sistema; "
  "volcado de memoria; tiempo de actividad; zona horaria; fecha y hora; reloj del sistema; idioma del sistema; configuración regional; administrador de tareas; "
  "monitor del sistema; sistema operativo; escritorio; sesión; usuario actual; variables del sistema; recursos; rendimiento; cuello de botella; "
  "sistema de inicio; reinicio forzado; arranque dual; máquina virtual; contenedor; imagen del sistema; restaurar sistema; configuración de fábrica; "
  "mantenimiento; limpieza del sistema; registro de eventos; diagnóstico; información del sistema; versión del núcleo; arquitectura",
 "Usuarios y seguridad": "usuario; grupo; administrador; contraseña; cifrado; clave; clave pública; clave privada; certificado; firma digital; autenticación; autorización; "
  "permiso; acceso denegado; cortafuegos; antivirus; malware; virus; vulnerabilidad; huella dactilar; doble factor; token; bloqueo de pantalla; privacidad; "
  "confianza; auditoría; ataque; amenaza; cuenta; cuenta de invitado; crear usuario; cambiar contraseña; olvidé mi contraseña; contraseña segura; "
  "reconocimiento facial; llave de seguridad; sesión iniciada; sesión caducada; acceso remoto; conexión segura; cifrar disco; descifrar; "
  "origen desconocido; actualización de seguridad; copia segura; borrado seguro; intruso; filtración; robo de datos; suplantación; "
  "estafa en línea; control parental; permisos de aplicación; cámara y micrófono; ubicación; protección de datos; consentimiento",
 "Paquetes e instalación": "paquete; instalar; desinstalar; actualizar; repositorio; dependencia; biblioteca; compilar; código fuente; binario; ejecutable; licencia; "
  "software libre; tienda de aplicaciones; gestor de paquetes; instalador; configuración; preferencias; complemento; extensión; controlador de dispositivo; "
  "programa; aplicación; actualización automática; versión nueva; versión anterior; volver a la versión anterior; buscar actualizaciones; "
  "descargar actualización; reiniciar para actualizar; limpiar paquetes; fuente de software; clave de licencia; acuerdo de licencia; "
  "instalación completa; instalación mínima; ejecutable portátil; paquete roto; conflicto de paquetes",
 "Red e internet": "red; dirección IP; puerto; protocolo; conexión; desconexión; wifi; cable de red; enrutador; puerta de enlace; dominio; servidor; cliente; solicitud; "
  "respuesta; paquete de datos; ancho de banda; latencia; velocidad de descarga; subir; descargar; transmitir; proxy; correo; dirección web; navegador; "
  "página web; sitio web; enlace; servidor web; red local; internet; nube; bluetooth; datos móviles; punto de acceso; compartir conexión; contraseña de red; "
  "red inalámbrica; señal débil; sin conexión; conectar; desconectar; reconectar; olvidar red; velocidad de conexión; prueba de velocidad; "
  "nombre de red; red pública; red privada; red privada virtual; dirección de correo; bandeja de entrada; archivo adjunto; enviado; borrador; correo no deseado; "
  "transferencia de archivos; compartir archivo; transmisión; sincronizar; descarga interrumpida; tráfico de red; interfaz de red; adaptador de red",
 "Hardware y dispositivos": "computadora; portátil; tableta; teléfono; reloj inteligente; placa base; procesador; núcleo del procesador; memoria rápida; disco duro; "
  "unidad de estado sólido; tarjeta gráfica; pantalla; teclado; ratón; panel táctil; pantalla táctil; impresora; escáner; cámara; micrófono; altavoz; auriculares; "
  "puerto USB; cable; cargador; batería; ventilador; temperatura; sensor; GPS; acelerómetro; lector de tarjetas; monitor; proyector; consola de juegos; "
  "robot; dron; impresora 3D; televisor inteligente; altavoz inteligente; domótica; internet de las cosas; microcontrolador; firmware; mando; "
  "cámara web; teclado numérico; puerto de carga; carga inalámbrica; pantalla externa; puerto de video; salida de audio; entrada de audio; tarjeta de sonido; "
  "fuente de poder; sobrecalentamiento; enchufe; regulador de voltaje; nivel de batería; batería baja; dispositivo externo; dispositivo conectado; "
  "expulsar dispositivo; periférico; circuito; chip; placa; pantalla de tinta; lector de huellas",
 "Interfaz de escritorio": "ventana; menú; botón; icono; barra de tareas; escritorio; panel; fondo de pantalla; tema; cursor; puntero; clic; doble clic; arrastrar; soltar; "
  "desplazar; acercar; alejar; minimizar; maximizar; cerrar; pestaña; cuadro de diálogo; lista; casilla de verificación; campo de texto; barra de desplazamiento; "
  "barra de progreso; notificación; bandeja del sistema; centro de control; buscador; lanzador; favoritos; atajo de teclado; tecla; mayúsculas; control; "
  "escape; intro; retroceso; tabulador; resolución; brillo; volumen; silenciar; modo oscuro; accesibilidad; lector de pantalla; tamaño de letra; tipografía; "
  "teclado en pantalla; multitarea; pantalla completa; captura de pantalla; portapapeles; selector; deslizador; interruptor; menú contextual; "
  "barra de menús; barra de herramientas; barra de estado; área de trabajo; escritorio virtual; cambiar de ventana; ventana flotante; ordenar ventanas; "
  "icono de programa; papelera de reciclaje; pantalla de bloqueo; pantalla de inicio de sesión; salvapantallas; ahorro de energía; "
  "fondo; color de acento; transparencia; animaciones; sonido del sistema; ratón lento; velocidad del puntero; lupa; contraste alto; subtítulos; "
  "tecla de función; tecla de flecha; tecla de borrar; barra espaciadora; combinación de teclas; copiar y pegar; menú de aplicaciones; buscar aplicaciones",
 "Aplicaciones cotidianas": "navegador; correo electrónico; calendario; contactos; mensajes; calculadora; reloj; alarma; cronómetro; temporizador; notas; editor de texto; "
  "procesador de textos; hoja de cálculo; presentación; lector de PDF; galería; reproductor de música; reproductor de video; grabadora de voz; mapas; "
  "administrador de archivos; monitor del sistema; configuración; visor de imágenes; editor de imágenes; videollamada; chat; red social; juego; clima; "
  "banca en línea; lista de tareas; traductor; diccionario; agenda; recordatorio; evento; invitación; cita; zona horaria del reloj; "
  "libro electrónico; lector de noticias; radio; podcast; tienda en línea; carrito de compras; pago en línea; billetera digital; código QR; "
  "escaneo de documentos; firma electrónica; formulario; encuesta; aplicación de mensajería; llamada de voz; buzón de voz; fotos; álbum",
 "Edición y documentos": "texto; párrafo; línea; columna; fila; celda; tabla; gráfico; formato; negrita; cursiva; subrayado; copiar; pegar; cortar; deshacer; rehacer; "
  "buscar; reemplazar; seleccionar todo; guardar; guardar como; abrir; nuevo; imprimir; exportar; importar; vista previa; página; margen; tipo de letra; "
  "color; alinear; lista con viñetas; lista numerada; imagen; insertar; borrar; revisión ortográfica; comentario; plantilla; documento; encabezado; "
  "pie de página; número de página; sangría; interlineado; salto de página; fórmula; función; hoja; libro; diapositiva; transición; "
  "orden alfabético; filtrar datos; ordenar datos; gráfico de barras; gráfico circular; tabla dinámica; combinar celdas; "
  "guardado automático; historial de cambios; versión del documento; compartir documento; modo lectura; modo edición; solo lectura del documento",
 "Programación": "programa; código; lenguaje de programación; variable; constante; función; parámetro; valor; tipo de dato; número entero; número decimal; "
  "cadena de texto; lista; arreglo; conjunto; objeto; clase; método; módulo; biblioteca; compilador; intérprete; depurador; error de sintaxis; error de ejecución; "
  "excepción; condición; bucle; recursión; algoritmo; estructura de datos; pila; cola; árbol; grafo; comentario; prueba; prueba unitaria; repositorio; rama; "
  "fusión; confirmar cambios; solicitud de cambios; integración continua; despliegue; contenedor; máquina virtual; interfaz de programación; "
  "marco de trabajo; base de código; refactorizar; documentación; código abierto; depuración; rendimiento; optimizar; fuga de memoria; concurrencia; "
  "asíncrono; evento; bit; byte; binario; hexadecimal; codificación de caracteres; versión de código; control de versiones; conflicto de fusión; "
  "punto de interrupción; paso a paso; traza de errores; registro de ejecución; módulo de prueba; cobertura de pruebas; "
  "parámetro opcional; valor por defecto; verdadero; falso; nulo; operador; asignación; comparación; expresión; sentencia; bloque de código; "
  "ámbito; puntero; referencia; copia profunda; hash; diccionario de datos; iterar; mapear; filtrar lista; ordenar lista; buscar en lista; "
  "entrada y salida; leer archivo; escribir archivo; serializar; analizar texto; plantilla de código; generador; compilación; enlazar; "
  "paquete de código; dependencia de código; versión mayor; versión menor; compatibilidad; obsoleto; retrocompatible; error crítico; parche de código",
 "Bases de datos y datos": "base de datos; tabla; registro de datos; campo; clave primaria; consulta; índice; relación; transacción; esquema; formato de archivo; "
  "serialización; compresión; hash; metadatos; análisis de datos; almacén de datos; caché; filtro; agrupar; total; promedio; máximo; mínimo; mediana; "
  "columna de datos; fila de datos; unir tablas; insertar registro; actualizar registro; borrar registro; copia de la base de datos; respaldo; "
  "integridad; duplicado; valor vacío; dato; información; conjunto de datos; muestra; estadística; correlación; visualización; tablero; "
  "exportar datos; importar datos; limpiar datos; formato de fecha; formato de número; separador; codificación",
 "Web y nube": "página web; sitio web; navegador; servidor web; alojamiento web; nube; servicio en la nube; almacenamiento en la nube; sincronizar; cuenta; "
  "inicio de sesión; registro de usuario; formulario; botón de enviar; aplicación web; comercio electrónico; buscador; anuncio; cookies; suscripción; "
  "phishing; blog; foro; comentario en línea; reseña; marcador; historial de navegación; pestaña privada; descargas; extensión del navegador; "
  "dirección web; enlace roto; página no encontrada; error del servidor; carga lenta; buscar en la web; resultados de búsqueda; "
  "compartir enlace; copiar enlace; abrir en nueva pestaña; actualizar página; página de inicio; cerrar sesión en línea; mi cuenta; "
  "plataforma; servicio; usuario registrado; invitado; perfil; avatar; seguidor; publicación; mensaje directo; etiqueta; tendencia",
 "Multimedia": "imagen; fotografía; video; audio; música; resolución; píxel; formato de imagen; formato de audio; grabar; reproducir; pausar; detener; adelantar; "
  "retroceder; subtítulos; transmisión en vivo; edición de video; brillo de imagen; contraste; recortar; emoji; álbum de fotos; lista de reproducción; "
  "volumen alto; ecualizador; micrófono silenciado; cámara frontal; cámara trasera; flash; enfocar; zoom de cámara; toma; clip; pista; "
  "duración; velocidad de reproducción; repetir; aleatorio; siguiente pista; pista anterior; pantalla de video; calidad de imagen; compresión de video",
 "Inteligencia artificial y automatización": "inteligencia artificial; aprendizaje automático; modelo; datos de entrenamiento; asistente virtual; reconocimiento de voz; síntesis de voz; "
  "traducción automática; visión por computadora; automatización; bot; reconocimiento de texto; predicción; clasificación; recomendación; "
  "robótica; sensor inteligente; macro; flujo de trabajo; tarea automática; regla automática; activador; sugerencia; corrección automática",
 "Móviles": "aplicación móvil; notificación; permisos de la aplicación; modo avión; no molestar; ahorro de batería; datos móviles; tarjeta SIM; llamada; "
  "mensaje de texto; pantalla de inicio; gesto; deslizar; tocar; pellizcar; rotación de pantalla; reconocimiento facial; ubicación; brújula; linterna; "
  "carga rápida; copia en la nube; actualización de aplicaciones; botón de inicio; botón de encendido; botón de volumen; vibración; tono de llamada; "
  "llamada perdida; llamada entrante; contestar; rechazar; marcar; teclado del teléfono; número de teléfono; contacto favorito; bloquear número; "
  "pantalla siempre encendida; modo silencio; modo vibración; hotspot; roaming; cobertura; sin señal; mensaje multimedia; buzón de entrada",
 "Servidores y administración": "servidor; servicio; puerto; balanceador de carga; monitoreo; métrica; alerta; registro de errores; copia de seguridad; restauración; despliegue; "
  "contenedor; imagen de contenedor; orquestación; escalado; alta disponibilidad; redundancia; recuperación ante desastres; tiempo de inactividad; "
  "mantenimiento; migración; entorno de producción; entorno de pruebas; certificado de seguridad; proxy inverso; tarea periódica; centro de datos; "
  "máquina física; máquina virtual; recurso; cuota; límite; configuración del servidor; reinicio del servicio; estado del servicio; "
  "arrancar servicio; detener servicio; habilitar servicio; deshabilitar servicio; registro del servicio; acceso remoto seguro; llave de acceso; "
  "administrador de sistemas; usuario del servicio; copia programada; retención de copias; verificación de copias",
 "Mensajes y estados del sistema": "error; advertencia; información; éxito; fallo; cargando; esperando; listo; ocupado; desconectado; conectado; activo; inactivo; disponible; "
  "no disponible; obligatorio; opcional; válido; inválido; desconocido; no encontrado; acceso denegado; permiso denegado; sin espacio; sin conexión; "
  "tiempo agotado; cancelar; aceptar; aplicar; reintentar; omitir; continuar; atrás; siguiente; finalizar; confirmar; ¿está seguro?; se perderán los datos; "
  "requiere reiniciar; actualización disponible; descargando; instalando; completado; en curso; pausado; cancelado; guardando; guardado; "
  "no se pudo guardar; no se pudo abrir; archivo no encontrado; el archivo ya existe; nombre no válido; contraseña incorrecta; "
  "operación completada; operación fallida; inténtalo de nuevo; espera un momento; sin resultados; vacío; seleccionar; más información; "
  "ver detalles; ocultar; mostrar; restablecer; predeterminado; avanzado; básico; general; sobre; acerca de; versión actual; licencia; ayuda; soporte",
}

# Siglas y nombres técnicos: se miden aparte porque necesitan una regla de préstamo (nombre propio o transcripción), no vocabulario nuevo.
SIGLAS = ("USB; WiFi; Bluetooth; HTTP; HTTPS; DNS; IP; URL; HTML; CSS; JavaScript; Python; SQL; JSON; XML; CSV; PDF; GPS; GPU; CPU; RAM; ROM; SSD; HDD; BIOS; UEFI; "
          "Linux; Windows; Android; iOS; macOS; Git; GitHub; SSH; FTP; VPN; TLS; SSL; API; SDK; IDE; IA; PIN; QR; SIM; LED; LCD; HDMI; Ethernet; Wi-Fi; TCP; UDP; MAC; ASCII; Unicode; UTF-8")

STOP = {"de", "del", "la", "el", "los", "las", "un", "una", "en", "con", "por", "para", "y", "a", "al", "o", "mi", "se", "no", "es", "que", "su", "sus", "lo"}


def glosas(m):
    """Mismos significados que cobertura_dominios.py: parte sin paréntesis, alternativas «a / b», alias cortos entre paréntesis y glosas que empiezan por el concepto."""
    base = re.sub(r"\s*\(.*?\)", "", m)
    out = {x.strip().lower().replace("/a", "") for x in base.split(" / ")}
    for par in re.findall(r"\((.*?)\)", m):
        if len(par.split()) <= 2 and not par.startswith(("de ", "del ")): out.add(par.strip().lower())
    out |= {x.split()[0] for x in list(out) if len(x.split()) > 1 and x.split()[1] in ("de", "del", "web", "conectada", "según")}
    return out


L = {}      # concepto -> [formas Owee]
for f in ("lexico.tsv", "lexico_ciencias.tsv"):
    for l in (aqui / f).read_text(encoding="utf8").splitlines()[1:]:
        c = l.split("\t")
        for g in glosas(c[3]): L.setdefault(g, []).append(c[0])


def sin_acento(s): return s.translate(str.maketrans("áéíóúü", "aeiouu"))


def palabras_clave(c):
    return [w for w in re.findall(r"[a-záéíóúüñ]+", c.lower()) if w not in STOP and len(w) > 2]


def estado(c):
    c = c.lower().strip("¿? ")
    ws = L.get(c, [])
    if ws: return "hay", ", ".join(ws[:3])
    claves = palabras_clave(c)
    if len(claves) > 1 and all(L.get(k) for k in claves):
        return "componible", " + ".join(L[k][0] for k in claves)
    return "falta", ""


def main():
    md, solo_falta = "--md" in sys.argv, "--falta" in sys.argv
    filas, tot, vistos = [], {"hay": 0, "componible": 0, "falta": 0}, set()
    out = ["# Cobertura de informática / TI para oweelinux", "", "Generado por `02_Diccionario/datos/cobertura_it.py`. Lista de trabajo, no norma.", "",
           "| Área | Conceptos | Hay | Componible | Falta | Cobertura |", "|---|---|---|---|---|---|"]
    detalle = []
    for area, texto in AREAS.items():
        cs = []
        for c in (x.strip() for x in texto.split(";")):
            if c and c not in vistos: vistos.add(c); cs.append(c)
        est = {c: estado(c) for c in cs}
        n = {k: sum(1 for e, _ in est.values() if e == k) for k in tot}
        for k in tot: tot[k] += n[k]
        out.append(f"| {area} | {len(cs)} | {n['hay']} | {n['componible']} | {n['falta']} | {100 * n['hay'] // max(len(cs), 1)} % |")
        detalle.append((area, est))
    N = sum(tot.values())
    out.append(f"| **Total** | {N} | {tot['hay']} | {tot['componible']} | {tot['falta']} | **{100 * tot['hay'] / N:.0f} %** |")
    out += ["", f"Con las construcciones componibles resueltas se llegaría a {100 * (tot['hay'] + tot['componible']) / N:.0f} %. Meta: 80 % con palabra o construcción definida.", ""]
    siglas = [s.strip() for s in SIGLAS.split(";")]
    out.append(f"**Siglas y nombres técnicos:** {len(siglas)} (se resuelven con una regla de préstamo; ver `nombres_propios.tsv` y `adaptar_nombre.py`).")
    out += ["", "## Lo que falta, por área", ""]
    for area, est in detalle:
        out.append(f"- **{area}:** " + (", ".join(c for c, (e, _) in est.items() if e == "falta") or "—"))
    out += ["", "## Componibles (hay que fijar el compuesto)", ""]
    for area, est in detalle:
        comp = [f"{c} = {w}" for c, (e, w) in est.items() if e == "componible"]
        if comp: out.append(f"- **{area}:** " + "; ".join(comp))
    if md:
        for area, est in detalle:
            out += ["", f"## {area}", "", "| Concepto | Estado | Owee |", "|---|---|---|"] + [f"| {c} | {e} | {w} |" for c, (e, w) in est.items()]
    texto = "\n".join(out) + "\n"
    if solo_falta:
        for area, est in detalle:
            for c, (e, _) in est.items():
                if e == "falta": print(f"{area}\t{c}")
    elif md:
        (aqui / "cobertura_it.md").write_text(texto, encoding="utf8"); print(f"escrito cobertura_it.md ({len(texto.splitlines())} líneas)")
    else:
        print(texto)


main()
