"""Tabla de ordenes Owee -> ordenes reales. Orden SOV: primero los argumentos, al final la orden (tambien se acepta la orden primero).
Todas las palabras existen en el lexico (se comprueba en tests/test_ordenes.py)."""

# palabra Owee: (orden real, significado en español, interno?)
ORDENES = {
    "luma-salo":   ("ls", "ver / listar"),
    "duma":        ("@cd", "ir a otra carpeta"),
    "ka-kore":     ("pwd", "dónde estoy"),
    "lodu":        ("cat", "leer un archivo"),
    "dare-se":     ("cp", "copiar"),
    "duma-dare":   ("mv", "mover"),
    "nuse-dare":   ("rm", "borrar"),
    "kopa":        ("mkdir", "crear contenedor (carpeta)"),
    "doke-kopa":   ("touch", "crear archivo"),
    "loke-pema":   ("echo", "mostrar / decir"),
    "kera-nume":   ("grep", "buscar texto"),
    "luma-kera":   ("find", "encontrar archivos"),
    "gase-dare":   ("clear", "limpiar la pantalla"),
    "duma-ba":     ("@salir", "salir"),
    "galo":        ("@ayuda", "ayuda"),
    "tera-sena":   ("date", "fecha y hora"),
    "nara-kade":   ("whoami", "quién soy"),
    "fela-tase":   ("ps", "procesos"),
    "gune-dare":   ("kill", "terminar un proceso"),
    "raga-dare":   ("sort", "ordenar"),
    "bema-dare":   ("wc", "contar"),
    "nado-pode":   ("chmod", "permisos"),
    "pu-dure":     ("sleep", "esperar"),
    "meka-gora":   ("uname", "sistema"),
    "doke-gore-po": ("tar", "comprimir"),
    "se-mede":     ("diff", "comparar"),
}
