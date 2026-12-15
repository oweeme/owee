#!/usr/bin/env python3
"""Genera prestamos_tecnicos.tsv: marcas, programas y siglas técnicas (Gramática 1.1 §14: se escriben por el sonido, con inicial mayúscula).
Las siglas se leen como se dicen en español (URL = «u-erre-ele»). No son palabras del léxico: son préstamos con una forma fija.
Uso: python3 prestamos_tecnicos.py   (la lista sale de las palabras más frecuentes de los programas del equipo; ver cobertura_interfaz.py)"""
import pathlib, sys
aqui = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
from adaptar_nombre import adaptar, valido

# marca -> cómo suena en español (si es distinto de como se escribe)
MARCAS = {"Google": "Gugol", "Brave": "Breiv", "Gemini": "Yemini", "Chrome": "Krom", "Chromium": "Kromium", "Vivaldi": "Bibaldi", "Yandex": "Yandeks",
          "Microsoft": "Maikrosoft", "Windows": "Uindous", "Firefox": "Faierfoks", "Signal": "Signal", "Wallet": "Uolet", "OneDrive": "Uandraib", "Drive": "Draib",
          "Android": "Androide", "Linux": "Linuks", "Python": "Paiton", "Java": "Yaba", "GIMP": "Gimp", "Inkscape": "Inkskeip", "Audacity": "Audasiti",
          "KDE": "ka de e", "Plasma": "Plasma", "Okular": "Okular", "Etcher": "Echer", "Podman": "Podman", "PyCharm": "Paicharm", "Noto": "Noto",
          "Cookie": "Kuki", "Proxy": "Proksi", "Token": "Token", "Avatar": "Abatar", "Zoom": "Sum", "Pin": "Pin", "Store": "Estor", "Browser": "Brauser",
          "JavaScript": "Yabaskript", "Ctrl": "Kontrol", "Alt": "Alto", "Firmware": "Fermuer", "Tor": "Toro", "Net": "Neto", "ChromeOS": "Kromo o ese", "Pay": "Pei", "Beta": "Beta", "Arial": "Arial", "Serif": "Serif", "Alice": "Alis", "Netscape": "Netskeip", "Intro": "Intro", "Escape": "Eskeip", "Tab": "Tab", "Dron": "Dron", "Hash": "Yash", "Chip": "Chip", "Flash": "Flash", "Clip": "Klip", "Bot": "Bot"}
# sigla -> cómo se dice en español
SIGLAS = {"URL": "u erre ele", "PDF": "pe de efe", "USB": "u ese be", "DNS": "de ene ese", "HTML": "a che te eme ele", "RGB": "erre ge be",
          "SVG": "ese be ge", "RSA": "erre ese a", "TLS": "te ele ese", "SHA": "ese a che a", "VPN": "be pe ene", "IP": "i pe", "CPU": "se pe u",
          "GPU": "ge pe u", "RAM": "erre a eme", "SSH": "ese ese a che", "API": "a pe i", "JSON": "yeison", "CSS": "se ese ese", "XML": "equis eme ele",
          "WiFi": "uifi", "JPEG": "yeipeg", "PNG": "pe ene ge", "GIF": "yif", "ISO": "i ese o", "BIOS": "bios", "HTTP": "a che te te pe", "HTTPS": "a che te te pe ese", "DVD": "de be de", "SSL": "ese ese ele", "IPv": "i pe be", "HID": "a i de", "PKCS": "pe ka se ese", "JIS": "yota i ese", "CVC": "se be se", "MIDI": "midi", "CJK": "se yota ka"}
filas = [("marca", m, adaptar(v).replace(" ", "").capitalize() if " " in v else adaptar(v)) for m, v in MARCAS.items()] + [("sigla", s, adaptar(v).replace(" ", "").capitalize()) for s, v in SIGLAS.items()]
mal = [(o, w) for t, o, w in filas if not valido(w)]
(aqui / "prestamos_tecnicos.tsv").write_text("tipo\toriginal\towee\n" + "".join(f"{t}\t{o}\t{w}\n" for t, o, w in filas), encoding="utf8")
print(f"{len(filas)} préstamos -> prestamos_tecnicos.tsv" + (f"; fonología inválida: {mal}" if mal else ""))
