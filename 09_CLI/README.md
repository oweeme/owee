# owee (CLI) — versión 0.1, fases 1 y 2

Terminal en Owee: se escribe en romano y se ve en glifos (Owee Script). Es una capa sobre el bash real; sin red, sin IA, solo biblioteca estándar de Python.

    09_CLI/bin/owee                 # terminal interactiva (teclas: ← → ↑ ↓, Tab, Ctrl+L, Ctrl+D)
    09_CLI/bin/owee -c "luma-salo"  # una orden
    09_CLI/bin/owee frase "texto"   # cualquier texto a glifos (lo no-Owee se adapta por el sonido)
    09_CLI/bin/owee roman <glifos>  # glifos a romano
    09_CLI/bin/owee dic agua        # diccionario (forma en glifos + significado)

Orden SOV: `README.md lodu` (leer), `suna kopa` (crear carpeta), `luma-salo | bema-dare`. Tabla de órdenes en `owee/ordenes.py`. Los nombres de archivo se guardan tal cual en disco; se ven adaptados al sonido y se pueden escribir en su forma Owee (`readame-mede`).
Pruebas: `python3 -m unittest discover -s 09_CLI/tests -t 09_CLI`
Requiere la fuente Owee instalada para ver los glifos.
