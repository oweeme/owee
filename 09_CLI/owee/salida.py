"""Traduccion de la salida de las ordenes a Owee Script (fase 3, nivel basico)."""
import re
from . import glifos

# mensajes habituales del sistema -> frases Owee (ver 08_Integracion/Guia_Frases_Interfaz.md: "X pode no" = no se pudo X)
ERRORES = [
    (r"No such file or directory|No existe el archivo", "luma-kera pode no"),
    (r"Permission denied|Permiso denegado", "nado-pode no"),
    (r"File exists|El fichero ya existe", "doke-kopa pe-kopa"),
    (r"Is a directory|Es un directorio", "kopa"),
    (r"Not a directory", "kopa no"),
    (r"command not found", "galo pode no"),
]


def linea(texto):
    t = texto.rstrip("\n")
    for patron, owee in ERRORES:
        if re.search(patron, t, re.I):
            campos = [c.strip() for c in t.split(":")]
            objeto = campos[1] if len(campos) >= 3 else ""
            return (glifos.mostrar(objeto) + " " if objeto else "") + glifos.to_script(owee)
    return glifos.mostrar(t)


def texto(t):
    return "\n".join(linea(l) for l in t.split("\n")) if t else t
