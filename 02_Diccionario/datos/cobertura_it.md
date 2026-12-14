# Cobertura de informática / TI para oweelinux

Generado por `02_Diccionario/datos/cobertura_it.py`. Lista de trabajo, no norma.

| Área | Conceptos | Hay | Componible | Falta | Cobertura |
|---|---|---|---|---|---|
| Consola y comandos | 68 | 29 | 15 | 24 | 42 % |
| Archivos y almacenamiento | 50 | 23 | 14 | 13 | 46 % |
| Procesos y sistema | 67 | 34 | 18 | 15 | 50 % |
| Usuarios y seguridad | 57 | 26 | 10 | 21 | 45 % |
| Paquetes e instalación | 38 | 19 | 7 | 12 | 50 % |
| Red e internet | 65 | 32 | 17 | 16 | 49 % |
| Hardware y dispositivos | 68 | 28 | 8 | 32 | 41 % |
| Interfaz de escritorio | 91 | 41 | 24 | 26 | 45 % |
| Aplicaciones cotidianas | 56 | 20 | 5 | 31 | 35 % |
| Edición y documentos | 66 | 32 | 8 | 26 | 48 % |
| Programación | 102 | 44 | 15 | 43 | 43 % |
| Bases de datos y datos | 48 | 14 | 17 | 17 | 29 % |
| Web y nube | 44 | 9 | 11 | 24 | 20 % |
| Multimedia | 41 | 17 | 11 | 13 | 41 % |
| Inteligencia artificial y automatización | 24 | 8 | 4 | 12 | 33 % |
| Móviles | 42 | 9 | 14 | 19 | 21 % |
| Servidores y administración | 39 | 7 | 14 | 18 | 17 % |
| Mensajes y estados del sistema | 69 | 32 | 5 | 32 | 46 % |
| **Total** | 1035 | 424 | 217 | 394 | **41 %** |

Con las construcciones componibles resueltas se llegaría a 62 %. Meta: 80 % con palabra o construcción definida.

**Siglas y nombres técnicos:** 56 (se resuelven con una regla de préstamo; ver `nombres_propios.tsv` y `adaptar_nombre.py`).

## Lo que falta, por área

- **Consola y comandos:** listar, crear carpeta, filtrar, contar, comparar, enlace simbólico, directorio actual, ruta absoluta, ruta relativa, comodín, historial de comandos, entrada estándar, salida estándar, error estándar, intérprete de comandos, aviso de comandos, superusuario, editar, concatenar, expresión regular, unir, tiempo de espera, ejecución en segundo plano, primer plano
- **Archivos y almacenamiento:** fecha de modificación, solo lectura, espacio usado, disco duro, memoria USB, disco externo, archivo dañado, archivo comprimido, permisos de archivo, abrir con, vaciar papelera, árbol de carpetas, carpeta compartida
- **Procesos y sistema:** matar proceso, carga del sistema, arranque, gestor de arranque, volcado de memoria, tiempo de actividad, configuración regional, administrador de tareas, usuario actual, variables del sistema, recursos, sistema de inicio, reinicio forzado, arranque dual, arquitectura
- **Usuarios y seguridad:** cifrado, clave pública, clave privada, firma digital, acceso denegado, doble factor, token, cuenta de invitado, crear usuario, olvidé mi contraseña, contraseña segura, reconocimiento facial, sesión iniciada, sesión caducada, acceso remoto, conexión segura, copia segura, borrado seguro, control parental, permisos de aplicación, consentimiento
- **Paquetes e instalación:** código fuente, gestor de paquetes, actualización automática, versión nueva, buscar actualizaciones, limpiar paquetes, fuente de software, instalación completa, instalación mínima, ejecutable portátil, paquete roto, conflicto de paquetes
- **Red e internet:** dirección IP, desconexión, enrutador, velocidad de descarga, proxy, dirección web, servidor web, datos móviles, reconectar, red pública, red privada, red privada virtual, enviado, transferencia de archivos, descarga interrumpida, adaptador de red
- **Hardware y dispositivos:** portátil, reloj inteligente, unidad de estado sólido, tarjeta gráfica, pantalla táctil, puerto USB, GPS, acelerómetro, lector de tarjetas, consola de juegos, dron, impresora 3D, televisor inteligente, altavoz inteligente, domótica, internet de las cosas, microcontrolador, firmware, cámara web, teclado numérico, puerto de carga, carga inalámbrica, pantalla externa, fuente de poder, sobrecalentamiento, regulador de voltaje, batería baja, dispositivo externo, chip, placa, pantalla de tinta, lector de huellas
- **Interfaz de escritorio:** clic, cuadro de diálogo, lanzador, mayúsculas, escape, intro, retroceso, tabulador, tipografía, multitarea, pantalla completa, selector, deslizador, menú contextual, barra de menús, área de trabajo, escritorio virtual, ventana flotante, ordenar ventanas, pantalla de inicio de sesión, salvapantallas, animaciones, barra espaciadora, combinación de teclas, menú de aplicaciones, buscar aplicaciones
- **Aplicaciones cotidianas:** mensajes, cronómetro, temporizador, notas, procesador de textos, presentación, lector de PDF, galería, reproductor de música, reproductor de video, grabadora de voz, mapas, administrador de archivos, visor de imágenes, banca en línea, lista de tareas, agenda, recordatorio, zona horaria del reloj, libro electrónico, lector de noticias, podcast, carrito de compras, billetera digital, código QR, escaneo de documentos, firma electrónica, encuesta, aplicación de mensajería, fotos, álbum
- **Edición y documentos:** párrafo, celda, negrita, cursiva, subrayado, guardar como, vista previa, lista con viñetas, lista numerada, revisión ortográfica, sangría, interlineado, salto de página, fórmula, diapositiva, transición, orden alfabético, filtrar datos, gráfico de barras, gráfico circular, tabla dinámica, combinar celdas, guardado automático, historial de cambios, modo edición, solo lectura del documento
- **Programación:** número entero, número decimal, compilador, error de sintaxis, error de ejecución, recursión, estructura de datos, pila, prueba unitaria, confirmar cambios, solicitud de cambios, integración continua, interfaz de programación, marco de trabajo, refactorizar, depuración, concurrencia, hexadecimal, codificación de caracteres, conflicto de fusión, punto de interrupción, traza de errores, registro de ejecución, cobertura de pruebas, valor por defecto, verdadero, nulo, expresión, bloque de código, copia profunda, hash, mapear, filtrar lista, leer archivo, escribir archivo, serializar, generador, compilación, enlazar, versión mayor, versión menor, retrocompatible, error crítico
- **Bases de datos y datos:** clave primaria, relación, transacción, serialización, total, máximo, mínimo, unir tablas, respaldo, integridad, duplicado, dato, estadística, correlación, visualización, tablero, codificación
- **Web y nube:** alojamiento web, inicio de sesión, botón de enviar, aplicación web, comercio electrónico, cookies, phishing, blog, reseña, pestaña privada, descargas, enlace roto, página no encontrada, carga lenta, buscar en la web, resultados de búsqueda, abrir en nueva pestaña, página de inicio, mi cuenta, usuario registrado, invitado, avatar, seguidor, mensaje directo
- **Multimedia:** adelantar, retroceder, transmisión en vivo, edición de video, álbum de fotos, ecualizador, micrófono silenciado, cámara frontal, cámara trasera, flash, zoom de cámara, toma, clip
- **Inteligencia artificial y automatización:** síntesis de voz, traducción automática, automatización, bot, recomendación, robótica, sensor inteligente, macro, tarea automática, regla automática, activador, corrección automática
- **Móviles:** aplicación móvil, permisos de la aplicación, no molestar, tarjeta SIM, pantalla de inicio, pellizcar, brújula, carga rápida, actualización de aplicaciones, botón de inicio, botón de encendido, llamada perdida, llamada entrante, marcar, contacto favorito, pantalla siempre encendida, hotspot, roaming, cobertura
- **Servidores y administración:** balanceador de carga, registro de errores, restauración, orquestación, escalado, alta disponibilidad, redundancia, recuperación ante desastres, tiempo de inactividad, entorno de pruebas, proxy inverso, tarea periódica, reinicio del servicio, acceso remoto seguro, administrador de sistemas, copia programada, retención de copias, verificación de copias
- **Mensajes y estados del sistema:** esperando, no disponible, inválido, no encontrado, permiso denegado, tiempo agotado, aplicar, reintentar, ¿está seguro?, se perderán los datos, requiere reiniciar, descargando, instalando, completado, pausado, cancelado, guardando, guardado, no se pudo guardar, no se pudo abrir, archivo no encontrado, el archivo ya existe, contraseña incorrecta, operación completada, operación fallida, inténtalo de nuevo, espera un momento, sin resultados, restablecer, general, acerca de, versión actual

## Componibles (hay que fijar el compuesto)

- **Consola y comandos:** buscar texto = kera-nume + doke-beka; directorio personal = doke-kopa-seta + nara-pase; raíz del sistema = nelo-taro + sena-beka; variable de entorno = bara + gora; limpiar pantalla = gase-dare + loke-tabe; código de salida = foma-beka + doke-pema; ver contenido = luma-salo + kopa-kema; cola de archivo = bora-gune + doke-kopa; ancho de línea = kado-gore + loka; programar tarea = foma-beka-dare + daro-pu; repetir comando = kelo-fena + dare-reka; terminar proceso = gune-dare + fela-tase; sesión de terminal = kade-tera + duma-kuma; ventana de terminal = loke-kopa + duma-kuma; copiar y pegar en terminal = dare-se + dare-se-fena + duma-kuma
- **Archivos y almacenamiento:** nombre de archivo = sena-nara + doke-kopa; archivo oculto = doke-kopa + luma-no; archivo temporal = doke-kopa + dure-po; archivo de texto = doke-kopa + doke-beka; archivo binario = doke-kopa + du-banu; archivo de configuración = doke-kopa + foma-fena; espacio libre = nuse-sena + tulupo; tarjeta de memoria = fedo-kema + mena; recuperar archivo = doke-rude + doke-kopa; ordenar por nombre = raga-dare + sena-nara; buscar archivo = kera-nume + doke-kopa; arrastrar archivo = delo-duma + doke-kopa; unidad de red = kedo + rela-doke; cuota de disco = fese-bema + mena-goda
- **Procesos y sistema:** segundo plano = du-pose + kuma-sena; uso de memoria = kade + mena; uso de procesador = kade + lodu-beka; módulo del núcleo = mado-palo + meka-gora-doma; modo seguro = mode + fadu-fedo; modo de recuperación = mode + doke-rude; actualización del sistema = tame-telo + sena-beka; registro del sistema = telo-tera-mena + sena-beka; fallo del sistema = meka-bosa + sena-beka; reloj del sistema = tera-mede-meka + sena-beka; idioma del sistema = saro-reka + sena-beka; cuello de botella = tume-rela + shupu; imagen del sistema = remu + sena-beka; restaurar sistema = doke-rude + sena-beka; configuración de fábrica = foma-fena + dare-kema-kuma; limpieza del sistema = gase + sena-beka; información del sistema = doke + sena-beka; versión del núcleo = tera-dore + meka-gora-doma
- **Usuarios y seguridad:** bloqueo de pantalla = fadu-kose + loke-tabe; cambiar contraseña = telo + sena-fadu; llave de seguridad = nado-feke + fadu; cifrar disco = doke-kose + mena-goda; origen desconocido = pado-kore + lare-no; actualización de seguridad = tame-telo + fadu; robo de datos = delo-bosa + doke; estafa en línea = kume-tare-no + loka; cámara y micrófono = datuma + sone-gura-meka; protección de datos = fadu-dare + doke
- **Paquetes e instalación:** software libre = mado-foma + tulupo; versión anterior = tera-dore + pe; volver a la versión anterior = pe-duma + tera-dore + pe; descargar actualización = lu-doke-gura + tame-telo; reiniciar para actualizar = pado-telo + tame-telo; clave de licencia = kose-sena + pode-beka; acuerdo de licencia = rena-se + pode-beka
- **Red e internet:** cable de red = kura-rela + rela-doke; puerta de enlace = kuma-nado + kore-rela; paquete de datos = kema-lobe + doke; ancho de banda = kado-gore + sone-naro; punto de acceso = gune-sena + nado; compartir conexión = saro-pema + rela; contraseña de red = sena-fadu + rela-doke; señal débil = sena-pema + faro-po; sin conexión = so + rela; olvidar red = mena-no + rela-doke; velocidad de conexión = sape + rela; prueba de velocidad = kare-mede + sape; nombre de red = sena-nara + rela-doke; dirección de correo = tora + reka-rela; compartir archivo = saro-pema + doke-kopa; tráfico de red = doke-duma + rela-doke; interfaz de red = nara-meka-rela + rela-doke
- **Hardware y dispositivos:** núcleo del procesador = meka-gora-doma + lodu-beka; puerto de video = suna-meka-kuma + dulu; salida de audio = doke-pema + doke-sone; entrada de audio = doke-gura + doke-sone; tarjeta de sonido = fedo-kema + sone; nivel de batería = tase-pose + enu-kopa; dispositivo conectado = meka-reka + rela-mora; expulsar dispositivo = delo-ba + meka-reka
- **Interfaz de escritorio:** campo de texto = taro-nelo-kore + doke-beka; barra de desplazamiento = palo-loka + loke-duma; bandeja del sistema = gura-kopa + sena-beka; centro de control = choma + tera-dore-mena; atajo de teclado = sape-nado + maku-tabe; modo oscuro = mode + salo-po; lector de pantalla = lodu-nara + loke-tabe; tamaño de letra = gore + beka-palo; teclado en pantalla = maku-tabe + loke-tabe; barra de estado = palo-loka + te-dore; cambiar de ventana = telo + loke-kopa; icono de programa = sena-gore-po + mado-foma; papelera de reciclaje = dabo-kopa + kade-pu-kelo; pantalla de bloqueo = loke-tabe + fadu-kose; ahorro de energía = bado-fena + enu; color de acento = salo-lafe + sone-faro; sonido del sistema = sone + sena-beka; ratón lento = batupu + sape-po; velocidad del puntero = sape + pose-feke; contraste alto = balo + go-gore; tecla de función = maku-tada + funa; tecla de flecha = maku-tada + duma-sena; tecla de borrar = maku-tada + nuse-dare; copiar y pegar = dare-se + dare-se-fena
- **Aplicaciones cotidianas:** editor de texto = lodu-beka + doke-beka; tienda en línea = kume-kuma + loka; pago en línea = fedo + loka; llamada de voz = shuse + reka-sone-dore; buzón de voz = reka-sena-kopa + reka-sone-dore
- **Edición y documentos:** seleccionar todo = dese-kera + kema-fese; tipo de letra = doke-dore + beka-palo; pie de página = kalu-gune + lodu-tabe; número de página = banu + lodu-tabe; ordenar datos = raga-dare + doke; versión del documento = tera-dore + beka-kema; compartir documento = saro-pema + beka-kema; modo lectura = mode + lodu
- **Programación:** base de código = poru-gura + foma-beka; fuga de memoria = kose-bosa + mena; versión de código = tera-dore + foma-beka; paso a paso = nado + nado; módulo de prueba = mado-palo + kare-mede; parámetro opcional = funa-doke + moke-no; diccionario de datos = reka-doke + doke; ordenar lista = raga-dare + doke-raga; buscar en lista = kera-nume + doke-raga; entrada y salida = doke-gura + doke-pema; analizar texto = palo-karo + doke-beka; plantilla de código = foma-dore + foma-beka; paquete de código = kema-lobe + foma-beka; dependencia de código = moke-rela + foma-beka; parche de código = rude-mado + foma-beka
- **Bases de datos y datos:** registro de datos = telo-tera-mena + doke; formato de archivo = dore-mode + doke-kopa; análisis de datos = palo-karo + doke; almacén de datos = kema-seta-kuma + doke; columna de datos = kola + doke; fila de datos = raga + doke; insertar registro = bo-fena + telo-tera-mena; actualizar registro = tame-telo + telo-tera-mena; borrar registro = nuse-dare + telo-tera-mena; copia de la base de datos = dare-se-fadu + poru-gura + doke; valor vacío = bado + nuse; conjunto de datos = seta + doke; exportar datos = doke-duma-ba + doke; importar datos = doke-duma-bo + doke; limpiar datos = gase-dare + doke; formato de fecha = dore-mode + loda-sena; formato de número = dore-mode + banu
- **Web y nube:** servicio en la nube = galo-mado + sura-suna; almacenamiento en la nube = mena-kopa + sura-suna; registro de usuario = telo-tera-mena + nara-kade; comentario en línea = doke-reka + loka; historial de navegación = kade-mena + rela-duma; extensión del navegador = kopa-dore + gora-rela-duma; error del servidor = kare-no + meka-pema; compartir enlace = saro-pema + kore-rela; copiar enlace = dare-se + kore-rela; actualizar página = tame-telo + lodu-tabe; cerrar sesión en línea = kose + kade-tera + loka
- **Multimedia:** formato de imagen = dore-mode + remu; formato de audio = dore-mode + doke-sone; brillo de imagen = salo-gore + remu; lista de reproducción = doke-raga + suma-dare; volumen alto = bola + go-gore; velocidad de reproducción = sape + suma-dare; siguiente pista = pu-nado + sone-sora; pista anterior = sone-sora + pe; pantalla de video = loke-tabe + dulu; calidad de imagen = lafe + remu; compresión de video = doke-gore-po + dulu
- **Inteligencia artificial y automatización:** reconocimiento de voz = lare-gade + reka-sone-dore; visión por computadora = luma-salo + meka-mado; reconocimiento de texto = lare-gade + doke-beka; flujo de trabajo = suna-duma + daro
- **Móviles:** modo avión = mode + sura-meka; ahorro de batería = bado-fena + enu-kopa; mensaje de texto = reka-sena + doke-beka; rotación de pantalla = loda + loke-tabe; copia en la nube = dare-se-fadu + sura-suna; botón de volumen = lorudu + bola; teclado del teléfono = maku-tabe + pegu; número de teléfono = banu + pegu; bloquear número = fadu-kose + banu; modo silencio = mode + sone-nuse; modo vibración = mode + kelo-duma; sin señal = so + sena-pema; mensaje multimedia = reka-sena + remu-sone; buzón de entrada = reka-sena-kopa + doke-gura
- **Servidores y administración:** imagen de contenedor = remu + kopa; entorno de producción = gora + dare-bema; certificado de seguridad = lare-sena + fadu; centro de datos = choma + doke; máquina física = meka + lare-fasa; configuración del servidor = foma-fena + meka-pema; estado del servicio = te-dore + galo-mado; arrancar servicio = meka-pado + galo-mado; detener servicio = dure-gune + galo-mado; habilitar servicio = pode-tare + galo-mado; deshabilitar servicio = pode-no + galo-mado; registro del servicio = telo-tera-mena + galo-mado; llave de acceso = nado-feke + nado; usuario del servicio = nara-kade + galo-mado
- **Mensajes y estados del sistema:** sin espacio = so + nuse-sena; actualización disponible = tame-telo + nado-tare; nombre no válido = sena-nara + kare-mora; más información = pa + doke; ver detalles = luma-salo + palo-doke

## Consola y comandos

| Concepto | Estado | Owee |
|---|---|---|
| listar | falta |  |
| copiar | hay | dare-se |
| mover | hay | duma-dare |
| renombrar | hay | sena-nara-telo |
| borrar | hay | nuse-dare |
| eliminar | hay | nuse-dare |
| crear carpeta | falta |  |
| buscar texto | componible | kera-nume + doke-beka |
| filtrar | falta |  |
| ordenar | hay | raga-dare |
| contar | falta |  |
| comparar | falta |  |
| comprimir | hay | doke-gore-po |
| descomprimir | hay | doke-gore-pa |
| enlace simbólico | falta |  |
| propietario | hay | pase-nara |
| ejecutar | hay | mado-dare |
| directorio actual | falta |  |
| directorio personal | componible | doke-kopa-seta + nara-pase |
| raíz del sistema | componible | nelo-taro + sena-beka |
| ruta absoluta | falta |  |
| ruta relativa | falta |  |
| comodín | falta |  |
| redirigir | hay | tora-fena |
| tubería | hay | suna-duma-kore |
| variable de entorno | componible | bara + gora |
| alias | hay | sena-gade |
| historial de comandos | falta |  |
| autocompletar | hay | meka-mude |
| salir | hay | duma-ba |
| limpiar pantalla | componible | gase-dare + loke-tabe |
| ayuda | hay | galo |
| manual | hay | maku-dare |
| argumento | hay | funa-doke |
| opción | hay | dese-seta |
| entrada estándar | falta |  |
| salida estándar | falta |  |
| error estándar | falta |  |
| código de salida | componible | foma-beka + doke-pema |
| script | hay | dare-reka-beka |
| intérprete de comandos | falta |  |
| terminal | hay | duma-kuma, dare-reka-kore |
| comando | hay | dare-reka |
| consola | hay | futege-meka |
| aviso de comandos | falta |  |
| superusuario | falta |  |
| ver contenido | componible | luma-salo + kopa-kema |
| editar | falta |  |
| concatenar | falta |  |
| cabecera | hay | tume-beka |
| cola de archivo | componible | bora-gune + doke-kopa |
| ancho de línea | componible | kado-gore + loka |
| expresión regular | falta |  |
| sustituir | hay | kume-dare |
| extraer | hay | delo-ba |
| unir | falta |  |
| dividir | hay | palo-dare |
| programar tarea | componible | foma-beka-dare + daro-pu |
| repetir comando | componible | kelo-fena + dare-reka |
| tiempo de espera | falta |  |
| ejecución en segundo plano | falta |  |
| primer plano | falta |  |
| interrumpir | hay | dure-gune |
| terminar proceso | componible | gune-dare + fela-tase |
| reanudar | hay | pu-duma |
| sesión de terminal | componible | kade-tera + duma-kuma |
| ventana de terminal | componible | loke-kopa + duma-kuma |
| copiar y pegar en terminal | componible | dare-se + dare-se-fena + duma-kuma |

## Archivos y almacenamiento

| Concepto | Estado | Owee |
|---|---|---|
| archivo | hay | doke-kopa |
| carpeta | hay | doke-kopa-seta |
| ruta | hay | duma-kore, duma-nado |
| extensión | hay | kopa-dore |
| nombre de archivo | componible | sena-nara + doke-kopa |
| tamaño | hay | gore |
| fecha de modificación | falta |  |
| partición | hay | mena-palo |
| disco | hay | mena-goda |
| montar | hay | nado-fena |
| desmontar | hay | nado-gune |
| formatear | hay | dore-fena |
| sistema de archivos | hay | doke-kopa-foma |
| papelera | hay | dabo-kopa |
| archivo oculto | componible | doke-kopa + luma-no |
| archivo temporal | componible | doke-kopa + dure-po |
| atajo | hay | sape-nado |
| metadatos | hay | doke-gade |
| lectura | hay | lodu, lodu-doke |
| escritura | hay | beka |
| solo lectura | falta |  |
| archivo de texto | componible | doke-kopa + doke-beka |
| archivo binario | componible | doke-kopa + du-banu |
| archivo de configuración | componible | doke-kopa + foma-fena |
| registro | hay | telo-tera-mena |
| espacio libre | componible | nuse-sena + tulupo |
| espacio usado | falta |  |
| unidad | hay | kedo |
| disco duro | falta |  |
| memoria USB | falta |  |
| tarjeta de memoria | componible | fedo-kema + mena |
| disco externo | falta |  |
| copia de seguridad | hay | dare-se-fadu |
| restaurar | hay | doke-rude |
| recuperar archivo | componible | doke-rude + doke-kopa |
| archivo dañado | falta |  |
| archivo comprimido | falta |  |
| propiedades | hay | lafe-seta |
| permisos de archivo | falta |  |
| abrir con | falta |  |
| ordenar por nombre | componible | raga-dare + sena-nara |
| buscar archivo | componible | kera-nume + doke-kopa |
| arrastrar archivo | componible | delo-duma + doke-kopa |
| vaciar papelera | falta |  |
| duplicar | hay | dare-se |
| árbol de carpetas | falta |  |
| carpeta compartida | falta |  |
| unidad de red | componible | kedo + rela-doke |
| instantánea | hay | tera-gogu |
| cuota de disco | componible | fese-bema + mena-goda |

## Procesos y sistema

| Concepto | Estado | Owee |
|---|---|---|
| proceso | hay | fela-tase, mado-tera |
| hilo | hay | mado-raga |
| servicio | hay | galo-mado |
| demonio | hay | gu-mado |
| tarea programada | hay | tera-daro |
| segundo plano | componible | du-pose + kuma-sena |
| matar proceso | falta |  |
| señal | hay | sena-pema |
| prioridad | hay | go-bado |
| memoria | hay | mena |
| intercambio | hay | kume |
| procesador | hay | lodu-beka, mado-kore |
| carga del sistema | falta |  |
| uso de memoria | componible | kade + mena |
| uso de procesador | componible | kade + lodu-beka |
| arranque | falta |  |
| gestor de arranque | falta |  |
| núcleo | hay | meka-gora-doma |
| módulo del núcleo | componible | mado-palo + meka-gora-doma |
| controlador | hay | meka-foma |
| iniciar sesión | hay | nado-bure |
| cerrar sesión | hay | nado-kose |
| apagar | hay | meka-gune |
| reiniciar | hay | pado-telo |
| suspender | hay | meka-sule |
| hibernar | hay | sule-pa |
| modo seguro | componible | mode + fadu-fedo |
| modo de recuperación | componible | mode + doke-rude |
| actualización del sistema | componible | tame-telo + sena-beka |
| versión | hay | tera-dore |
| parche | hay | rude-mado |
| registro del sistema | componible | telo-tera-mena + sena-beka |
| error | hay | kare-no |
| advertencia | hay | saku-reka |
| fallo del sistema | componible | meka-bosa + sena-beka |
| volcado de memoria | falta |  |
| tiempo de actividad | falta |  |
| zona horaria | hay | nate-kore |
| fecha y hora | hay | tera-sena |
| reloj del sistema | componible | tera-mede-meka + sena-beka |
| idioma del sistema | componible | saro-reka + sena-beka |
| configuración regional | falta |  |
| administrador de tareas | falta |  |
| monitor del sistema | hay | meka-paku |
| sistema operativo | hay | meka-gora |
| escritorio | hay | meka-tabe |
| sesión | hay | kade-tera |
| usuario actual | falta |  |
| variables del sistema | falta |  |
| recursos | falta |  |
| rendimiento | hay | sape-mado |
| cuello de botella | componible | tume-rela + shupu |
| sistema de inicio | falta |  |
| reinicio forzado | falta |  |
| arranque dual | falta |  |
| máquina virtual | hay | meka-dore |
| contenedor | hay | kopa |
| imagen del sistema | componible | remu + sena-beka |
| restaurar sistema | componible | doke-rude + sena-beka |
| configuración de fábrica | componible | foma-fena + dare-kema-kuma |
| mantenimiento | hay | rude-kelo |
| limpieza del sistema | componible | gase + sena-beka |
| registro de eventos | hay | telo-tera-mena |
| diagnóstico | hay | bosa-lare |
| información del sistema | componible | doke + sena-beka |
| versión del núcleo | componible | tera-dore + meka-gora-doma |
| arquitectura | falta |  |

## Usuarios y seguridad

| Concepto | Estado | Owee |
|---|---|---|
| usuario | hay | nara-kade |
| grupo | hay | ne |
| administrador | hay | meka-gora-bade |
| contraseña | hay | sena-fadu |
| cifrado | falta |  |
| clave | hay | kose-sena |
| clave pública | falta |  |
| clave privada | falta |  |
| certificado | hay | lare-sena |
| firma digital | falta |  |
| autenticación | hay | gade-kare |
| autorización | hay | nado-dese |
| permiso | hay | nado-pode |
| acceso denegado | falta |  |
| cortafuegos | hay | rela-fadu |
| antivirus | hay | mado-foma-fadu |
| malware | hay | mado-foma-bosa |
| virus | hay | nokoma |
| vulnerabilidad | hay | fadu-po |
| huella dactilar | hay | maku-sena |
| doble factor | falta |  |
| token | falta |  |
| bloqueo de pantalla | componible | fadu-kose + loke-tabe |
| privacidad | hay | nara-fadu |
| confianza | hay | fadu-lore |
| auditoría | hay | kare-lodu |
| ataque | hay | bosa-faro |
| amenaza | hay | saku-pu |
| cuenta | hay | nara-kade-gade |
| cuenta de invitado | falta |  |
| crear usuario | falta |  |
| cambiar contraseña | componible | telo + sena-fadu |
| olvidé mi contraseña | falta |  |
| contraseña segura | falta |  |
| reconocimiento facial | falta |  |
| llave de seguridad | componible | nado-feke + fadu |
| sesión iniciada | falta |  |
| sesión caducada | falta |  |
| acceso remoto | falta |  |
| conexión segura | falta |  |
| cifrar disco | componible | doke-kose + mena-goda |
| descifrar | hay | doke-bure |
| origen desconocido | componible | pado-kore + lare-no |
| actualización de seguridad | componible | tame-telo + fadu |
| copia segura | falta |  |
| borrado seguro | falta |  |
| intruso | hay | ba-nara |
| filtración | hay | kose-bosa |
| robo de datos | componible | delo-bosa + doke |
| suplantación | hay | gade-tare-no |
| estafa en línea | componible | kume-tare-no + loka |
| control parental | falta |  |
| permisos de aplicación | falta |  |
| cámara y micrófono | componible | datuma + sone-gura-meka |
| ubicación | hay | kore |
| protección de datos | componible | fadu-dare + doke |
| consentimiento | falta |  |

## Paquetes e instalación

| Concepto | Estado | Owee |
|---|---|---|
| paquete | hay | kema-lobe, mado-kema |
| instalar | hay | mado-foma-fena |
| desinstalar | hay | mado-foma-nuse |
| actualizar | hay | tame-telo |
| repositorio | hay | mado-foma-kuma |
| dependencia | hay | moke-rela |
| biblioteca | hay | mado-seta |
| compilar | hay | beka-telo |
| código fuente | falta |  |
| binario | hay | du-banu |
| ejecutable | hay | mado-dare-pode |
| licencia | hay | pode-beka |
| software libre | componible | mado-foma + tulupo |
| tienda de aplicaciones | hay | mado-foma-kume |
| gestor de paquetes | falta |  |
| instalador | hay | fena-feke |
| configuración | hay | foma-fena |
| preferencias | hay | nume-seta |
| complemento | hay | pa-mado |
| controlador de dispositivo | hay | meka-foma |
| programa | hay | mado-foma |
| aplicación | hay | dopunu |
| actualización automática | falta |  |
| versión nueva | falta |  |
| versión anterior | componible | tera-dore + pe |
| volver a la versión anterior | componible | pe-duma + tera-dore + pe |
| buscar actualizaciones | falta |  |
| descargar actualización | componible | lu-doke-gura + tame-telo |
| reiniciar para actualizar | componible | pado-telo + tame-telo |
| limpiar paquetes | falta |  |
| fuente de software | falta |  |
| clave de licencia | componible | kose-sena + pode-beka |
| acuerdo de licencia | componible | rena-se + pode-beka |
| instalación completa | falta |  |
| instalación mínima | falta |  |
| ejecutable portátil | falta |  |
| paquete roto | falta |  |
| conflicto de paquetes | falta |  |

## Red e internet

| Concepto | Estado | Owee |
|---|---|---|
| red | hay | rela-doke, reku |
| dirección IP | falta |  |
| puerto | hay | suna-meka-kuma, rela-nado |
| protocolo | hay | rela-foma |
| conexión | hay | rela |
| desconexión | falta |  |
| wifi | hay | sura-rela |
| cable de red | componible | kura-rela + rela-doke |
| enrutador | falta |  |
| puerta de enlace | componible | kuma-nado + kore-rela |
| dominio | hay | duno |
| servidor | hay | meka-pema |
| cliente | hay | meka-gura |
| solicitud | hay | nume-reka |
| respuesta | hay | reka-pema |
| paquete de datos | componible | kema-lobe + doke |
| ancho de banda | componible | kado-gore + sone-naro |
| latencia | hay | reka-dure |
| velocidad de descarga | falta |  |
| subir | hay | lu-doke-pema |
| descargar | hay | lu-doke-gura |
| transmitir | hay | sora-reka |
| proxy | falta |  |
| correo | hay | reka-rela |
| dirección web | falta |  |
| navegador | hay | gora-rela-duma |
| página web | hay | rela-tabe |
| sitio web | hay | rela-kuma |
| enlace | hay | kore-rela |
| servidor web | falta |  |
| red local | hay | rela-le |
| internet | hay | gora-rela |
| nube | hay | sura-suna |
| bluetooth | hay | meka-rela |
| datos móviles | falta |  |
| punto de acceso | componible | gune-sena + nado |
| compartir conexión | componible | saro-pema + rela |
| contraseña de red | componible | sena-fadu + rela-doke |
| red inalámbrica | hay | rela-sura |
| señal débil | componible | sena-pema + faro-po |
| sin conexión | componible | so + rela |
| conectar | hay | rela-dare |
| desconectar | hay | rela-bosa |
| reconectar | falta |  |
| olvidar red | componible | mena-no + rela-doke |
| velocidad de conexión | componible | sape + rela |
| prueba de velocidad | componible | kare-mede + sape |
| nombre de red | componible | sena-nara + rela-doke |
| red pública | falta |  |
| red privada | falta |  |
| red privada virtual | falta |  |
| dirección de correo | componible | tora + reka-rela |
| bandeja de entrada | hay | gura-kopa |
| archivo adjunto | hay | doke-rela |
| enviado | falta |  |
| borrador | hay | pado-beka |
| correo no deseado | hay | reka-dabo |
| transferencia de archivos | falta |  |
| compartir archivo | componible | saro-pema + doke-kopa |
| transmisión | hay | sora-reka |
| sincronizar | hay | se-tera-dare |
| descarga interrumpida | falta |  |
| tráfico de red | componible | doke-duma + rela-doke |
| interfaz de red | componible | nara-meka-rela + rela-doke |
| adaptador de red | falta |  |

## Hardware y dispositivos

| Concepto | Estado | Owee |
|---|---|---|
| computadora | hay | meka-mado |
| portátil | falta |  |
| tableta | hay | butapu |
| teléfono | hay | pegu |
| reloj inteligente | falta |  |
| placa base | hay | doma-tabe |
| núcleo del procesador | componible | meka-gora-doma + lodu-beka |
| memoria rápida | hay | mena-sape |
| unidad de estado sólido | falta |  |
| tarjeta gráfica | falta |  |
| pantalla | hay | loke-tabe |
| teclado | hay | maku-tabe |
| ratón | hay | batupu, pose-feke |
| panel táctil | hay | luma-tada-tabe |
| pantalla táctil | falta |  |
| impresora | hay | meka-beka |
| escáner | hay | salo-gura-meka |
| cámara | hay | datuma |
| micrófono | hay | sone-gura-meka |
| altavoz | hay | roshe |
| auriculares | hay | ropofe |
| puerto USB | falta |  |
| cable | hay | kura-rela |
| cargador | hay | enu-pema-feke |
| batería | hay | enu-kopa |
| ventilador | hay | dafonu |
| temperatura | hay | fure |
| sensor | hay | luma-meka |
| GPS | falta |  |
| acelerómetro | falta |  |
| lector de tarjetas | falta |  |
| monitor | hay | meka-paku |
| proyector | hay | salo-pema-meka |
| consola de juegos | falta |  |
| robot | hay | meka-daro |
| dron | falta |  |
| impresora 3D | falta |  |
| televisor inteligente | falta |  |
| altavoz inteligente | falta |  |
| domótica | falta |  |
| internet de las cosas | falta |  |
| microcontrolador | falta |  |
| firmware | falta |  |
| mando | hay | futege-feke |
| cámara web | falta |  |
| teclado numérico | falta |  |
| puerto de carga | falta |  |
| carga inalámbrica | falta |  |
| pantalla externa | falta |  |
| puerto de video | componible | suna-meka-kuma + dulu |
| salida de audio | componible | doke-pema + doke-sone |
| entrada de audio | componible | doke-gura + doke-sone |
| tarjeta de sonido | componible | fedo-kema + sone |
| fuente de poder | falta |  |
| sobrecalentamiento | falta |  |
| enchufe | hay | eleka-nado |
| regulador de voltaje | falta |  |
| nivel de batería | componible | tase-pose + enu-kopa |
| batería baja | falta |  |
| dispositivo externo | falta |  |
| dispositivo conectado | componible | meka-reka + rela-mora |
| expulsar dispositivo | componible | delo-ba + meka-reka |
| periférico | hay | ba-meka |
| circuito | hay | reku |
| chip | falta |  |
| placa | falta |  |
| pantalla de tinta | falta |  |
| lector de huellas | falta |  |

## Interfaz de escritorio

| Concepto | Estado | Owee |
|---|---|---|
| ventana | hay | loke-kopa, loke-nado |
| menú | hay | seta-nado |
| botón | hay | lorudu, tada-sena |
| icono | hay | sena-gore-po |
| barra de tareas | hay | daro-seta |
| panel | hay | tabe-kopa |
| fondo de pantalla | hay | loke-tabe-lobe |
| tema | hay | soma-choma |
| cursor | hay | beka-pose |
| puntero | hay | pose-feke |
| clic | falta |  |
| doble clic | hay | du-tada |
| arrastrar | hay | delo-duma |
| soltar | hay | delo-gune |
| desplazar | hay | loke-duma |
| acercar | hay | le-dare |
| alejar | hay | lu-dare |
| minimizar | hay | gore-po-dare |
| maximizar | hay | gore-pa-dare |
| cerrar | hay | kose |
| pestaña | hay | loke-kopa-palo, loke-lobe-nelo |
| cuadro de diálogo | falta |  |
| lista | hay | doke-raga |
| casilla de verificación | hay | kare-kopa |
| campo de texto | componible | taro-nelo-kore + doke-beka |
| barra de desplazamiento | componible | palo-loka + loke-duma |
| barra de progreso | hay | dure-loka |
| notificación | hay | reka-paku |
| bandeja del sistema | componible | gura-kopa + sena-beka |
| centro de control | componible | choma + tera-dore-mena |
| buscador | hay | kera-meka |
| lanzador | falta |  |
| favoritos | hay | lena-seta |
| atajo de teclado | componible | sape-nado + maku-tabe |
| tecla | hay | maku-tada |
| mayúsculas | falta |  |
| control | hay | tera-dore-mena |
| escape | falta |  |
| intro | falta |  |
| retroceso | falta |  |
| tabulador | falta |  |
| resolución | hay | pota-bema |
| brillo | hay | salo-gore |
| volumen | hay | bola, sone-gore |
| silenciar | hay | sone-nuse |
| modo oscuro | componible | mode + salo-po |
| accesibilidad | hay | nado-lafe |
| lector de pantalla | componible | lodu-nara + loke-tabe |
| tamaño de letra | componible | gore + beka-palo |
| tipografía | falta |  |
| teclado en pantalla | componible | maku-tabe + loke-tabe |
| multitarea | falta |  |
| pantalla completa | falta |  |
| captura de pantalla | hay | loke-tabe-kera |
| portapapeles | hay | dare-se-kopa |
| selector | falta |  |
| deslizador | falta |  |
| interruptor | hay | bure-kose-feke |
| menú contextual | falta |  |
| barra de menús | falta |  |
| barra de herramientas | hay | feke-seta |
| barra de estado | componible | palo-loka + te-dore |
| área de trabajo | falta |  |
| escritorio virtual | falta |  |
| cambiar de ventana | componible | telo + loke-kopa |
| ventana flotante | falta |  |
| ordenar ventanas | falta |  |
| icono de programa | componible | sena-gore-po + mado-foma |
| papelera de reciclaje | componible | dabo-kopa + kade-pu-kelo |
| pantalla de bloqueo | componible | loke-tabe + fadu-kose |
| pantalla de inicio de sesión | falta |  |
| salvapantallas | falta |  |
| ahorro de energía | componible | bado-fena + enu |
| fondo | hay | loke-tabe-lobe, gu-tabe |
| color de acento | componible | salo-lafe + sone-faro |
| transparencia | hay | salo-bure |
| animaciones | falta |  |
| sonido del sistema | componible | sone + sena-beka |
| ratón lento | componible | batupu + sape-po |
| velocidad del puntero | componible | sape + pose-feke |
| lupa | hay | gore-pa-feke |
| contraste alto | componible | balo + go-gore |
| subtítulos | hay | reka-lodu |
| tecla de función | componible | maku-tada + funa |
| tecla de flecha | componible | maku-tada + duma-sena |
| tecla de borrar | componible | maku-tada + nuse-dare |
| barra espaciadora | falta |  |
| combinación de teclas | falta |  |
| copiar y pegar | componible | dare-se + dare-se-fena |
| menú de aplicaciones | falta |  |
| buscar aplicaciones | falta |  |

## Aplicaciones cotidianas

| Concepto | Estado | Owee |
|---|---|---|
| correo electrónico | hay | reka-rela |
| calendario | hay | fusu-seta |
| contactos | hay | nara-seta |
| mensajes | falta |  |
| calculadora | hay | banu-meka |
| reloj | hay | tera-mede-meka, maku-tera |
| alarma | hay | sone-saku |
| cronómetro | falta |  |
| temporizador | falta |  |
| notas | falta |  |
| editor de texto | componible | lodu-beka + doke-beka |
| procesador de textos | falta |  |
| hoja de cálculo | hay | banu-mata |
| presentación | falta |  |
| lector de PDF | falta |  |
| galería | falta |  |
| reproductor de música | falta |  |
| reproductor de video | falta |  |
| grabadora de voz | falta |  |
| mapas | falta |  |
| administrador de archivos | falta |  |
| visor de imágenes | falta |  |
| editor de imágenes | hay | salo-sena-mado |
| videollamada | hay | dulu-shuse |
| chat | hay | te-reka |
| red social | hay | kumedo |
| juego | hay | lena-duma |
| clima | hay | sura-fure-tera |
| banca en línea | falta |  |
| lista de tareas | falta |  |
| traductor | hay | telo-reka-nara |
| diccionario | hay | reka-doke |
| agenda | falta |  |
| recordatorio | falta |  |
| evento | hay | telo-tera |
| invitación | hay | pedobo |
| cita | hay | tera-dese |
| zona horaria del reloj | falta |  |
| libro electrónico | falta |  |
| lector de noticias | falta |  |
| radio | hay | sone-meka |
| podcast | falta |  |
| tienda en línea | componible | kume-kuma + loka |
| carrito de compras | falta |  |
| pago en línea | componible | fedo + loka |
| billetera digital | falta |  |
| código QR | falta |  |
| escaneo de documentos | falta |  |
| firma electrónica | falta |  |
| formulario | hay | doke-gura-tabe |
| encuesta | falta |  |
| aplicación de mensajería | falta |  |
| llamada de voz | componible | shuse + reka-sone-dore |
| buzón de voz | componible | reka-sena-kopa + reka-sone-dore |
| fotos | falta |  |
| álbum | falta |  |

## Edición y documentos

| Concepto | Estado | Owee |
|---|---|---|
| texto | hay | doke-beka |
| párrafo | falta |  |
| línea | hay | loka |
| columna | hay | kola |
| fila | hay | raga |
| celda | falta |  |
| tabla | hay | delo-nuse-tabe, raga-kola |
| gráfico | hay | banu-remu |
| formato | hay | dore-mode |
| negrita | falta |  |
| cursiva | falta |  |
| subrayado | falta |  |
| pegar | hay | dare-se-fena |
| cortar | hay | delo-nuse |
| deshacer | hay | pe-telo |
| rehacer | hay | pu-telo |
| buscar | hay | kera-nume |
| reemplazar | hay | kume-dare |
| seleccionar todo | componible | dese-kera + kema-fese |
| guardar | hay | mena-fena |
| guardar como | falta |  |
| abrir | hay | bure |
| nuevo | hay | tame |
| imprimir | hay | beka-dare |
| exportar | hay | doke-duma-ba |
| importar | hay | doke-duma-bo |
| vista previa | falta |  |
| página | hay | lodu-tabe, rela-tabe |
| margen | hay | fese-sapa |
| tipo de letra | componible | doke-dore + beka-palo |
| color | hay | salo-lafe |
| alinear | hay | se-pose |
| lista con viñetas | falta |  |
| lista numerada | falta |  |
| imagen | hay | remu, salo-sena |
| insertar | hay | bo-fena |
| revisión ortográfica | falta |  |
| comentario | hay | doke-reka |
| plantilla | hay | foma-dore |
| documento | hay | beka-kema |
| encabezado | hay | tume-beka |
| pie de página | componible | kalu-gune + lodu-tabe |
| número de página | componible | banu + lodu-tabe |
| sangría | falta |  |
| interlineado | falta |  |
| salto de página | falta |  |
| fórmula | falta |  |
| función | hay | funa |
| hoja | hay | nelo-maku, banu-mata |
| libro | hay | beka-seta |
| diapositiva | falta |  |
| transición | falta |  |
| orden alfabético | falta |  |
| filtrar datos | falta |  |
| ordenar datos | componible | raga-dare + doke |
| gráfico de barras | falta |  |
| gráfico circular | falta |  |
| tabla dinámica | falta |  |
| combinar celdas | falta |  |
| guardado automático | falta |  |
| historial de cambios | falta |  |
| versión del documento | componible | tera-dore + beka-kema |
| compartir documento | componible | saro-pema + beka-kema |
| modo lectura | componible | mode + lodu |
| modo edición | falta |  |
| solo lectura del documento | falta |  |

## Programación

| Concepto | Estado | Owee |
|---|---|---|
| código | hay | foma-beka |
| lenguaje de programación | hay | foma-reka |
| variable | hay | bara |
| constante | hay | kenu |
| parámetro | hay | funa-doke |
| valor | hay | bado |
| tipo de dato | hay | doke-dore |
| número entero | falta |  |
| número decimal | falta |  |
| cadena de texto | hay | sena-rela |
| arreglo | hay | doke-mata |
| conjunto | hay | seta, ganu-dore-seta |
| objeto | hay | kema |
| clase | hay | kema-dore, fela-dure |
| método | hay | mode, funa-kema |
| módulo | hay | mado-palo |
| compilador | falta |  |
| intérprete | hay | mado-lodu |
| depurador | hay | bomo-feke |
| error de sintaxis | falta |  |
| error de ejecución | falta |  |
| excepción | hay | foma-ba |
| condición | hay | ke |
| bucle | hay | mado-kelo |
| recursión | falta |  |
| algoritmo | hay | mode-mado |
| estructura de datos | falta |  |
| pila | falta |  |
| cola | hay | bora-gune |
| árbol | hay | nelo-gore-pa, nelo-doke |
| grafo | hay | rela-seta |
| prueba | hay | kare-mede |
| prueba unitaria | falta |  |
| rama | hay | nelo-rela |
| fusión | hay | kema-rela |
| confirmar cambios | falta |  |
| solicitud de cambios | falta |  |
| integración continua | falta |  |
| despliegue | hay | loka-fena |
| interfaz de programación | falta |  |
| marco de trabajo | falta |  |
| base de código | componible | poru-gura + foma-beka |
| refactorizar | falta |  |
| documentación | hay | fela-beka |
| código abierto | hay | foma-beka-bure |
| depuración | falta |  |
| optimizar | hay | lafe-pa-dare |
| fuga de memoria | componible | kose-bosa + mena |
| concurrencia | falta |  |
| asíncrono | hay | se-tera-no |
| bit | hay | cho-be |
| byte | hay | cho-be-seta |
| hexadecimal | falta |  |
| codificación de caracteres | falta |  |
| versión de código | componible | tera-dore + foma-beka |
| control de versiones | hay | tera-dore-mena |
| conflicto de fusión | falta |  |
| punto de interrupción | falta |  |
| paso a paso | componible | nado + nado |
| traza de errores | falta |  |
| registro de ejecución | falta |  |
| módulo de prueba | componible | mado-palo + kare-mede |
| cobertura de pruebas | falta |  |
| parámetro opcional | componible | funa-doke + moke-no |
| valor por defecto | falta |  |
| verdadero | falta |  |
| falso | hay | tare-no |
| nulo | falta |  |
| operador | hay | mado-sena |
| asignación | hay | bado-pema |
| comparación | hay | se-mede |
| expresión | falta |  |
| sentencia | hay | saro-lare |
| bloque de código | falta |  |
| ámbito | hay | kore-fese |
| referencia | hay | sena-kore |
| copia profunda | falta |  |
| hash | falta |  |
| diccionario de datos | componible | reka-doke + doke |
| iterar | hay | kelo-fena |
| mapear | falta |  |
| filtrar lista | falta |  |
| ordenar lista | componible | raga-dare + doke-raga |
| buscar en lista | componible | kera-nume + doke-raga |
| entrada y salida | componible | doke-gura + doke-pema |
| leer archivo | falta |  |
| escribir archivo | falta |  |
| serializar | falta |  |
| analizar texto | componible | palo-karo + doke-beka |
| plantilla de código | componible | foma-dore + foma-beka |
| generador | falta |  |
| compilación | falta |  |
| enlazar | falta |  |
| paquete de código | componible | kema-lobe + foma-beka |
| dependencia de código | componible | moke-rela + foma-beka |
| versión mayor | falta |  |
| versión menor | falta |  |
| compatibilidad | hay | rela-pode |
| obsoleto | hay | gule-kade-no |
| retrocompatible | falta |  |
| error crítico | falta |  |
| parche de código | componible | rude-mado + foma-beka |

## Bases de datos y datos

| Concepto | Estado | Owee |
|---|---|---|
| base de datos | hay | doke-mena |
| registro de datos | componible | telo-tera-mena + doke |
| campo | hay | taro-nelo-kore |
| clave primaria | falta |  |
| consulta | hay | ka-doke |
| índice | hay | sena-raga |
| relación | falta |  |
| transacción | falta |  |
| esquema | hay | dore-remu |
| formato de archivo | componible | dore-mode + doke-kopa |
| serialización | falta |  |
| compresión | hay | doke-gore-po |
| análisis de datos | componible | palo-karo + doke |
| almacén de datos | componible | kema-seta-kuma + doke |
| caché | hay | mena-sape |
| filtro | hay | delo-mado |
| agrupar | hay | seta-dare |
| total | falta |  |
| promedio | hay | baga |
| máximo | falta |  |
| mínimo | falta |  |
| mediana | hay | neda |
| columna de datos | componible | kola + doke |
| fila de datos | componible | raga + doke |
| unir tablas | falta |  |
| insertar registro | componible | bo-fena + telo-tera-mena |
| actualizar registro | componible | tame-telo + telo-tera-mena |
| borrar registro | componible | nuse-dare + telo-tera-mena |
| copia de la base de datos | componible | dare-se-fadu + poru-gura + doke |
| respaldo | falta |  |
| integridad | falta |  |
| duplicado | falta |  |
| valor vacío | componible | bado + nuse |
| dato | falta |  |
| información | hay | doke |
| conjunto de datos | componible | seta + doke |
| muestra | hay | musa |
| estadística | falta |  |
| correlación | falta |  |
| visualización | falta |  |
| tablero | falta |  |
| exportar datos | componible | doke-duma-ba + doke |
| importar datos | componible | doke-duma-bo + doke |
| limpiar datos | componible | gase-dare + doke |
| formato de fecha | componible | dore-mode + loda-sena |
| formato de número | componible | dore-mode + banu |
| separador | hay | fese-sena |
| codificación | falta |  |

## Web y nube

| Concepto | Estado | Owee |
|---|---|---|
| alojamiento web | falta |  |
| servicio en la nube | componible | galo-mado + sura-suna |
| almacenamiento en la nube | componible | mena-kopa + sura-suna |
| inicio de sesión | falta |  |
| registro de usuario | componible | telo-tera-mena + nara-kade |
| botón de enviar | falta |  |
| aplicación web | falta |  |
| comercio electrónico | falta |  |
| anuncio | hay | kume-reka |
| cookies | falta |  |
| suscripción | hay | fedo-sora |
| phishing | falta |  |
| blog | falta |  |
| foro | hay | saro-tabe |
| comentario en línea | componible | doke-reka + loka |
| reseña | falta |  |
| marcador | hay | mena-pose |
| historial de navegación | componible | kade-mena + rela-duma |
| pestaña privada | falta |  |
| descargas | falta |  |
| extensión del navegador | componible | kopa-dore + gora-rela-duma |
| enlace roto | falta |  |
| página no encontrada | falta |  |
| error del servidor | componible | kare-no + meka-pema |
| carga lenta | falta |  |
| buscar en la web | falta |  |
| resultados de búsqueda | falta |  |
| compartir enlace | componible | saro-pema + kore-rela |
| copiar enlace | componible | dare-se + kore-rela |
| abrir en nueva pestaña | falta |  |
| actualizar página | componible | tame-telo + lodu-tabe |
| página de inicio | falta |  |
| cerrar sesión en línea | componible | kose + kade-tera + loka |
| mi cuenta | falta |  |
| plataforma | hay | mado-tabe |
| usuario registrado | falta |  |
| invitado | falta |  |
| perfil | hay | gade-seta |
| avatar | falta |  |
| seguidor | falta |  |
| publicación | hay | naro-pema |
| mensaje directo | falta |  |
| etiqueta | hay | sena-kema |
| tendencia | hay | tora-duma |

## Multimedia

| Concepto | Estado | Owee |
|---|---|---|
| fotografía | hay | gogu |
| video | hay | dulu |
| audio | hay | doke-sone |
| música | hay | lena-sone |
| píxel | hay | pota-salo |
| formato de imagen | componible | dore-mode + remu |
| formato de audio | componible | dore-mode + doke-sone |
| grabar | hay | mena-gura |
| reproducir | hay | duma-pado |
| pausar | hay | dure-kose |
| detener | hay | dure-gune |
| adelantar | falta |  |
| retroceder | falta |  |
| transmisión en vivo | falta |  |
| edición de video | falta |  |
| brillo de imagen | componible | salo-gore + remu |
| contraste | hay | balo |
| recortar | hay | delo-nuse |
| emoji | hay | dune-sena |
| álbum de fotos | falta |  |
| lista de reproducción | componible | doke-raga + suma-dare |
| volumen alto | componible | bola + go-gore |
| ecualizador | falta |  |
| micrófono silenciado | falta |  |
| cámara frontal | falta |  |
| cámara trasera | falta |  |
| flash | falta |  |
| enfocar | hay | paku-fena |
| zoom de cámara | falta |  |
| toma | falta |  |
| clip | falta |  |
| pista | hay | sone-sora |
| duración | hay | dure |
| velocidad de reproducción | componible | sape + suma-dare |
| repetir | hay | kelo-fena |
| aleatorio | hay | ranu |
| siguiente pista | componible | pu-nado + sone-sora |
| pista anterior | componible | sone-sora + pe |
| pantalla de video | componible | loke-tabe + dulu |
| calidad de imagen | componible | lafe + remu |
| compresión de video | componible | doke-gore-po + dulu |

## Inteligencia artificial y automatización

| Concepto | Estado | Owee |
|---|---|---|
| inteligencia artificial | hay | meka-rena |
| aprendizaje automático | hay | meka-tase |
| modelo | hay | dore-lare |
| datos de entrenamiento | hay | doke-fela |
| asistente virtual | hay | meka-galo |
| reconocimiento de voz | componible | lare-gade + reka-sone-dore |
| síntesis de voz | falta |  |
| traducción automática | falta |  |
| visión por computadora | componible | luma-salo + meka-mado |
| automatización | falta |  |
| bot | falta |  |
| reconocimiento de texto | componible | lare-gade + doke-beka |
| predicción | hay | lare-pu |
| clasificación | hay | fena-seta |
| recomendación | falta |  |
| robótica | falta |  |
| sensor inteligente | falta |  |
| macro | falta |  |
| flujo de trabajo | componible | suna-duma + daro |
| tarea automática | falta |  |
| regla automática | falta |  |
| activador | falta |  |
| sugerencia | hay | reka-galo |
| corrección automática | falta |  |

## Móviles

| Concepto | Estado | Owee |
|---|---|---|
| aplicación móvil | falta |  |
| permisos de la aplicación | falta |  |
| modo avión | componible | mode + sura-meka |
| no molestar | falta |  |
| ahorro de batería | componible | bado-fena + enu-kopa |
| tarjeta SIM | falta |  |
| llamada | hay | shuse |
| mensaje de texto | componible | reka-sena + doke-beka |
| pantalla de inicio | falta |  |
| gesto | hay | maku-reka |
| deslizar | hay | tada-duma |
| tocar | hay | luma-tada |
| pellizcar | falta |  |
| rotación de pantalla | componible | loda + loke-tabe |
| brújula | falta |  |
| linterna | hay | maku-salo |
| carga rápida | falta |  |
| copia en la nube | componible | dare-se-fadu + sura-suna |
| actualización de aplicaciones | falta |  |
| botón de inicio | falta |  |
| botón de encendido | falta |  |
| botón de volumen | componible | lorudu + bola |
| vibración | hay | kelo-duma |
| tono de llamada | hay | shuse-sone |
| llamada perdida | falta |  |
| llamada entrante | falta |  |
| contestar | hay | shuse-gura |
| rechazar | hay | gura-no |
| marcar | falta |  |
| teclado del teléfono | componible | maku-tabe + pegu |
| número de teléfono | componible | banu + pegu |
| contacto favorito | falta |  |
| bloquear número | componible | fadu-kose + banu |
| pantalla siempre encendida | falta |  |
| modo silencio | componible | mode + sone-nuse |
| modo vibración | componible | mode + kelo-duma |
| hotspot | falta |  |
| roaming | falta |  |
| cobertura | falta |  |
| sin señal | componible | so + sena-pema |
| mensaje multimedia | componible | reka-sena + remu-sone |
| buzón de entrada | componible | reka-sena-kopa + doke-gura |

## Servidores y administración

| Concepto | Estado | Owee |
|---|---|---|
| balanceador de carga | falta |  |
| monitoreo | hay | paku-mede |
| métrica | hay | mede-doke |
| alerta | hay | saku |
| registro de errores | falta |  |
| restauración | falta |  |
| imagen de contenedor | componible | remu + kopa |
| orquestación | falta |  |
| escalado | falta |  |
| alta disponibilidad | falta |  |
| redundancia | falta |  |
| recuperación ante desastres | falta |  |
| tiempo de inactividad | falta |  |
| migración | hay | kore-telo |
| entorno de producción | componible | gora + dare-bema |
| entorno de pruebas | falta |  |
| certificado de seguridad | componible | lare-sena + fadu |
| proxy inverso | falta |  |
| tarea periódica | falta |  |
| centro de datos | componible | choma + doke |
| máquina física | componible | meka + lare-fasa |
| recurso | hay | mase |
| cuota | hay | fese-bema |
| límite | hay | fese |
| configuración del servidor | componible | foma-fena + meka-pema |
| reinicio del servicio | falta |  |
| estado del servicio | componible | te-dore + galo-mado |
| arrancar servicio | componible | meka-pado + galo-mado |
| detener servicio | componible | dure-gune + galo-mado |
| habilitar servicio | componible | pode-tare + galo-mado |
| deshabilitar servicio | componible | pode-no + galo-mado |
| registro del servicio | componible | telo-tera-mena + galo-mado |
| acceso remoto seguro | falta |  |
| llave de acceso | componible | nado-feke + nado |
| administrador de sistemas | falta |  |
| usuario del servicio | componible | nara-kade + galo-mado |
| copia programada | falta |  |
| retención de copias | falta |  |
| verificación de copias | falta |  |

## Mensajes y estados del sistema

| Concepto | Estado | Owee |
|---|---|---|
| éxito | hay | kare-fese |
| fallo | hay | meka-bosa, kare-no |
| cargando | hay | gura-dure |
| esperando | falta |  |
| listo | hay | te-pode |
| ocupado | hay | daro-mude |
| desconectado | hay | rela-no |
| conectado | hay | rela-mora |
| activo | hay | pode-tare |
| inactivo | hay | pode-no |
| disponible | hay | nado-tare |
| no disponible | falta |  |
| obligatorio | hay | moke-tare |
| opcional | hay | moke-no |
| válido | hay | kare-mora |
| inválido | falta |  |
| desconocido | hay | lare-no |
| no encontrado | falta |  |
| permiso denegado | falta |  |
| sin espacio | componible | so + nuse-sena |
| tiempo agotado | falta |  |
| cancelar | hay | dese-no |
| aceptar | hay | dese-gura |
| aplicar | falta |  |
| reintentar | falta |  |
| omitir | hay | paku-no |
| continuar | hay | pu-duma |
| atrás | hay | pe-duma |
| siguiente | hay | pu-nado |
| finalizar | hay | gune-dare |
| confirmar | hay | tare-dare |
| ¿está seguro? | falta |  |
| se perderán los datos | falta |  |
| requiere reiniciar | falta |  |
| actualización disponible | componible | tame-telo + nado-tare |
| descargando | falta |  |
| instalando | falta |  |
| completado | falta |  |
| en curso | hay | gura-dure |
| pausado | falta |  |
| cancelado | falta |  |
| guardando | falta |  |
| guardado | falta |  |
| no se pudo guardar | falta |  |
| no se pudo abrir | falta |  |
| archivo no encontrado | falta |  |
| el archivo ya existe | falta |  |
| nombre no válido | componible | sena-nara + kare-mora |
| contraseña incorrecta | falta |  |
| operación completada | falta |  |
| operación fallida | falta |  |
| inténtalo de nuevo | falta |  |
| espera un momento | falta |  |
| sin resultados | falta |  |
| vacío | hay | nuse |
| seleccionar | hay | dese-kera |
| más información | componible | pa + doke |
| ver detalles | componible | luma-salo + palo-doke |
| ocultar | hay | loke-kose |
| mostrar | hay | loke-pema |
| restablecer | falta |  |
| predeterminado | hay | pado-foma |
| avanzado | hay | pa-lare |
| básico | hay | pado-lare |
| general | falta |  |
| sobre | hay | reka-lobe |
| acerca de | falta |  |
| versión actual | falta |  |
| soporte | hay | kefe |
