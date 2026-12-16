"""Editor de linea en modo crudo: lo que se teclea en romano aparece al instante en glifos."""
import os, sys, termios, tty
from . import glifos


def leer_linea(indicador, historial, completar=None):
    fd = sys.stdin.fileno()
    viejo = termios.tcgetattr(fd)
    buf, cur, h = [], 0, len(historial)
    cola = []

    def tecla():
        """Siguiente tecla: un caracter o una secuencia de escape completa."""
        nonlocal cola
        while not cola:
            datos = os.read(fd, 4096).decode("utf-8", "ignore")
            if not datos:
                return ""
            i = 0
            while i < len(datos):
                if datos[i] == "\x1b" and i + 2 < len(datos) + 0 and datos[i + 1] in "[O":
                    j = i + 2
                    while j < len(datos) - 1 and not datos[j].isalpha() and datos[j] != "~":
                        j += 1
                    cola.append(datos[i:j + 1]); i = j + 1
                else:
                    cola.append(datos[i]); i += 1
        return cola.pop(0)
    def pintar():
        txt = glifos.vista_edicion("".join(buf))
        antes = glifos.vista_edicion("".join(buf[:cur]))
        sys.stdout.write("\r\x1b[K" + indicador + txt + "\r" + "\x1b[%dC" % (len(_sin(indicador)) + len(antes)) if len(_sin(indicador)) + len(antes) else "\r\x1b[K" + indicador + txt + "\r")
        sys.stdout.flush()
    try:
        tty.setraw(fd)
        pintar()
        while True:
            c = tecla()
            if not c: return None
            if c in ("\r", "\n"):
                sys.stdout.write("\r\n"); return "".join(buf)
            if c == "\x03":
                sys.stdout.write("^C\r\n"); return ""
            if c == "\x04":
                if not buf: sys.stdout.write("\r\n"); return None
                continue
            if c == "\x0c":
                sys.stdout.write("\x1b[2J\x1b[H"); pintar(); continue
            if c in ("\x7f", "\b"):
                if cur: del buf[cur - 1]; cur -= 1
            elif c == "\x1b[D": cur = max(0, cur - 1)
            elif c == "\x1b[C": cur = min(len(buf), cur + 1)
            elif c == "\x1b[A":
                if h > 0: h -= 1; buf = list(historial[h]); cur = len(buf)
            elif c == "\x1b[B":
                h = min(len(historial), h + 1); buf = list(historial[h]) if h < len(historial) else []; cur = len(buf)
            elif c in ("\x01", "\x1b[H"): cur = 0
            elif c in ("\x05", "\x1b[F"): cur = len(buf)
            elif c == "\t" and completar:
                nuevo = completar("".join(buf[:cur]))
                if nuevo: buf[:cur] = list(nuevo); cur = len(nuevo)
            elif c.startswith("\x1b"): pass
            elif c.isprintable():
                for ch in c: buf.insert(cur, ch); cur += 1
            pintar()
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, viejo)


def _sin(s):
    return s
