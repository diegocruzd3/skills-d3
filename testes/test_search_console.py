import os
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "plugins", "seo-geo-d3", "skills", "seo-geo-d3", "scripts", "analisar_search_console.py")


def roda(*a):
    r = subprocess.run([sys.executable, SCRIPT, *a], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr
    return r.stdout


class SearchConsole(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.addCleanup(self.d.cleanup)

    def zip(self, nome, **arquivos):
        p = os.path.join(self.d.name, nome)
        with zipfile.ZipFile(p, "w") as z:
            for k, v in arquivos.items():
                z.writestr(k + ".csv", v)
        return p

    def test_portugues(self):
        cons = "Principais consultas,Cliques,Impressões,CTR,Posição\n" + "".join(
            'termo %d,10,100,"10%%","2,1"\n' % i for i in range(6)
        ) + 'titulo ruim,1,"1.000","0,1%","2,4"\nquase la,2,300,"0,7%","11,3"\nminha loja,50,60,"83%","1,0"\n'
        dias = "Data,Cliques,Impressões,CTR,Posição\n2026-12-01,60,900,x,\"5,0\"\n2026-12-02,63,1100,x,\"6,0\"\n"
        s = roda(self.zip("a.zip", Consultas=cons, Grafico=dias), "--marca", "Minha Loja")
        self.assertIn("123 cliques, 2.000 impressões", s)
        self.assertIn("Consultas com a marca: 50 cliques", s)
        fracas, quase = s.split("perto da primeira página")[0], s.split("perto da primeira página")[1]
        self.assertIn("titulo ruim | 1 | 1.000", fracas)
        self.assertNotIn("termo 1 ", fracas)
        self.assertIn("quase la", quase)

    def test_ingles_e_comparacao(self):
        def z(nome, c, dias):
            return self.zip(nome, Pages="Top pages,Clicks,Impressions,CTR,Position\nhttps://x.com/a,%d,1000,1%%,3.2\n" % c,
                            Dates="Date,Clicks,Impressions,CTR,Position\n" + "2026-12-01,1,10,1%,2.5\n" * dias)
        s = roda(z("d.zip", 30, 2), "--antes", z("a.zip", 10, 3))
        self.assertIn("https://x.com/a: +20", s)
        self.assertIn("tamanhos diferentes (3 e 2 dias)", s)


if __name__ == "__main__":
    unittest.main()
