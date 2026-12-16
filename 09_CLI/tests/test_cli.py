import os, subprocess, sys, tempfile, unittest, pty, time, select
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
from owee import glifos, ordenes
BIN = os.path.join(AQUI, "..", "bin", "owee")


def corre(c, cwd):
    p = subprocess.run([BIN, "-c", c], capture_output=True, text=True, cwd=cwd)
    return glifos.to_roman(p.stdout).strip()


class Motor(unittest.TestCase):
    def test_ida_vuelta(self):
        for t in ["suna mora", "Ana kuma 12", "doke-kopa"]:
            self.assertEqual(glifos.to_roman(glifos.to_script(t)), t)

    def test_adaptar(self):
        self.assertEqual(glifos.a_owee("file"), "fele")
        self.assertTrue(glifos.valida(glifos.a_owee("Permission")))

    def test_ordenes_en_lexico(self):
        base = os.path.join(AQUI, "..", "..", "02_Diccionario", "datos")
        formas = set()
        for f in ("lexico.tsv", "lexico_ciencias.tsv"):
            formas |= {l.split("\t")[0] for l in open(os.path.join(base, f), encoding="utf-8")}
        faltan = [k for k in ordenes.ORDENES if k not in formas]
        self.assertEqual(faltan, [])
        for k in ordenes.ORDENES:
            self.assertTrue(all(glifos.valida(x) for x in k.split("-")), k)


class Shell(unittest.TestCase):
    def test_flujo(self):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "README.md"), "w").write("hola\n")
            self.assertIn("readame-mede", corre("luma-salo", d))
            self.assertEqual(corre("readame-mede lodu", d), "ola")
            corre("suna kopa", d)
            self.assertTrue(os.path.isdir(os.path.join(d, "suna")))
            corre("nuse-dare", d)
            self.assertIn("luma-kera pode no", corre("nada lodu", d))
            self.assertTrue(corre("luma-salo | bema-dare", d))

    def test_teclado_vivo(self):
        pid, fd = pty.fork()
        if pid == 0:
            os.execv(BIN, [BIN])
        time.sleep(0.6)
        os.write(fd, b"suna\r"); time.sleep(0.4)
        os.write(fd, b"duma-ba\r"); time.sleep(0.5)
        salida = b""
        while select.select([fd], [], [], 0.2)[0]:
            try: salida += os.read(fd, 4096)
            except OSError: break
        os.waitpid(pid, 0)
        txt = glifos.to_roman(salida.decode("utf-8", "ignore"))
        self.assertIn("suna", txt)


if __name__ == "__main__":
    unittest.main()
