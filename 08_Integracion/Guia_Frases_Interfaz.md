# Guía de frases de interfaz en Owee (borrador 0.2)

Mensajes y botones de uso diario para oweelinux, el sitio y el futuro CLI de glifos. La fuente es
[`datos/ui_frases.tsv`](datos/ui_frases.tsv) (98 frases); se valida con
`python3 08_Integracion/herramientas/validar_frases.py`.

**Criterio de base (revisado en 0.2):** una frase solo usa palabras que ya existen completas en el léxico y cuya glosa contiene el sentido que se usa; nada se cambia de significado por contexto si la palabra no lo dice. Por eso en 0.2 se corrigieron: «Anterior» (`pe-duma`, no el `pe` suelto de pasado), «Salir» (`duma-ba`), «Cargando» (`doke gura te`, recibir datos; `pu-dure` es esperar), «Descargando» (`lu-doke-gura te`), «No se pudo X» (`X pode no`, «X no es posible»; `pode-no` significa desactivado) y «Batería baja» (`enu po`). Se retiró «Bienvenida» porque `reme` es amistad y todavía no hay palabra para saludar con bienvenida.

## Cómo se arma una frase de interfaz

1. **Orden sujeto - objeto - verbo (SOV).** `doke-kopa bure` = «abrir archivo»; `loke-tabe fadu-kose` = «bloquear pantalla».
2. **Negación con `no` después del verbo.** `doke-kopa luma-kera no` = «archivo no encontrado».
3. **Preguntas con `ka` al final.** `doke-kopa kume-dare ka` = «¿reemplazar el archivo?».
4. **Tiempo con una sola marca:** `pe` (pasado), `te` (ahora), `pu` (futuro). `lu-doke-gura te` = «descargando»; `doke pu pase-no` = «se perderán los datos». Lo imposible se dice con `pode no` («no es posible»): `mena-fena pode no` = «no se pudo guardar».
5. **Hecho / completado:** `gune-pe` después del verbo. `mena-fena gune-pe` = «guardado».
6. **Una forma, varios usos:** `nado-kose` sirve para «cerrar sesión», «acceso denegado» y «denegar» porque su glosa contiene los tres; el contexto decide entre sentidos que la palabra ya tiene.
7. **Botones:** en infinitivo corto, sin artículos ni verbos auxiliares.

### Botón

| Español | Owee |
|---|---|
| Aceptar | `dese-gura` |
| Cancelar | `dese-no` |
| Sí | `tare` |
| No | `no` |
| Guardar | `mena-fena` |
| Abrir | `bure` |
| Cerrar | `kose` |
| Aplicar | `fena-kade` |
| Siguiente | `pu-nado` |
| Anterior | `pe-duma` |
| Finalizar | `gune-dare` |
| Omitir | `paku-no` |
| Reintentar | `kelo-pode-dare` |
| Continuar | `pu-duma` |
| Rechazar | `gura-no` |
| Confirmar | `tare-dare` |
| Ayuda | `galo` |
| Detalles | `palo-doke` |
| Más información | `pa doke` |
| Reiniciar ahora | `te pado-telo` |
| Reiniciar más tarde | `pu-tera pado-telo` |
| Permitir | `nado-pode` |
| Denegar | `nado-kose` |

### Menú

| Español | Owee |
|---|---|
| Copiar | `dare-se` |
| Pegar | `fena` |
| Cortar | `delo-nuse` |
| Deshacer | `pe-telo` |
| Rehacer | `pu-telo` |
| Seleccionar todo | `kema-fese` |
| Buscar | `kera-nume` |
| Nuevo archivo | `doke-kopa tame` |
| Nueva carpeta | `kopa tame` |
| Abrir archivo | `doke-kopa bure` |
| Guardar como | `mena-fena sena-nara tame` |
| Imprimir | `beka-dare` |
| Compartir | `saro-pema` |
| Enviar | `pema` |
| Eliminar | `nuse-dare` |
| Vaciar la papelera | `dabo-kopa nuse-dare` |
| Salir | `duma-ba` |

### Cuenta

| Español | Owee |
|---|---|
| Iniciar sesión | `nado-bure` |
| Cerrar sesión | `nado-kose` |
| Cambiar contraseña | `sena-fadu telo` |

### Error

| Español | Owee |
|---|---|
| Contraseña incorrecta | `sena-fadu kare-no` |
| Acceso denegado | `nado-kose` |
| Operación fallida | `dare kare-no` |
| No se pudo guardar | `mena-fena pode no` |
| No se pudo abrir el archivo | `doke-kopa bure pode no` |
| Archivo no encontrado | `doke-kopa luma-kera no` |
| Error desconocido | `kare-no lare-no` |
| Se produjo un error | `kare-no pe mora` |
| Inténtalo de nuevo | `kelo-pode-dare` |
| No se pudo enviar el mensaje | `reka-sena pema pode no` |

### Estado

| Español | Owee |
|---|---|
| Cargando | `doke gura te` |
| Guardando | `mena-fena te` |
| Descargando | `lu-doke-gura te` |
| Actualizando | `tame-telo te` |
| Guardado | `mena-fena gune-pe` |
| Copiado | `dare-se gune-pe` |
| Descarga completada | `lu-doke-gura gune-pe` |
| Instalación completada | `mado-foma-fena gune-pe` |
| Operación completada | `dare gune-pe` |
| Sin conexión | `rela mora no` |
| Conectado | `rela mora` |
| Batería cargada | `enu-kopa mude` |
| Mensaje enviado | `reka-sena pema gune-pe` |

### Aviso

| Español | Owee |
|---|---|
| El archivo ya existe | `doke-kopa te mora` |
| Se perderán los datos | `doke pu pase-no` |
| Esta acción no se puede deshacer | `pe-telo pode no` |
| Espera un momento | `mota pu-dure` |
| Sin resultados | `kera-seta-nuse` |
| Almacenamiento lleno | `mena-kopa mude` |
| Batería baja | `enu po` |
| Conecte el cargador | `enu-pema-feke rela-dare` |
| Actualización disponible | `tame-telo nado-tare` |
| Requiere reiniciar | `pado-telo-moke` |
| Tienes un mensaje nuevo | `tu reka-sena tame gura` |
| Llamada perdida | `shuse-pase-no` |
| Llamada entrante | `shuse-duma-bo` |

### Pregunta

| Español | Owee |
|---|---|
| ¿Reemplazar el archivo? | `doke-kopa kume-dare ka` |
| ¿Eliminar este archivo? | `doke-kopa le nuse-dare ka` |
| ¿Quiere confirmar? | `tu tare-dare nume ka` |
| ¿Quiere continuar? | `tu pu-duma nume ka` |
| ¿Permitir el acceso a la cámara? | `datuma nado-pode ka` |

### Ajustes

| Español | Owee |
|---|---|
| Red inalámbrica | `rela-sura` |
| No molestar | `dema-no-mode` |
| Copia de seguridad | `dare-se-fadu` |
| Restaurar | `doke-rude` |

### Sistema

| Español | Owee |
|---|---|
| Apagar | `meka-gune` |
| Reiniciar | `pado-telo` |
| Suspender | `meka-sule` |
| Bloquear pantalla | `loke-tabe fadu-kose` |
| Pantalla completa | `loke-tabe fese` |

### Tiempo

| Español | Owee |
|---|---|
| Hoy | `te-fusu` |
| Ayer | `pe-fusu` |
| Mañana | `pu-fusu` |

### Cortesía

| Español | Owee |
|---|---|
| Gracias | `gura-lena` |
| Perdón | `bosa-rude` |
