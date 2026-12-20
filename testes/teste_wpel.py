#!/usr/bin/env python3
"""Testes do wpel sem internet e sem WordPress: leitura dos campos, mudança na cópia local e ids novos.

Rodar: python3 testes/teste_wpel.py
"""
import importlib.machinery, importlib.util, json, os, subprocess, sys, tempfile, unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
_ld = importlib.machinery.SourceFileLoader("wpel", os.path.join(AQUI, "..", "wpel"))
_sp = importlib.util.spec_from_loader("wpel", _ld)
wpel = importlib.util.module_from_spec(_sp)
_ld.exec_module(wpel)

PAGINA = [{"id": "a1", "elType": "container", "settings": {}, "elements": [
    {"id": "b1", "elType": "widget", "widgetType": "heading", "settings": {"title": "Olá"}, "elements": []},
    {"id": "b2", "elType": "widget", "widgetType": "text-editor", "settings": {"editor": "<p>Texto antigo</p>"}, "elements": []},
    {"id": "b3", "elType": "widget", "widgetType": "button",
     "settings": {"text": "Fale conosco", "link": {"url": "#contato"}}, "elements": []},
    {"id": "b4", "elType": "widget", "widgetType": "divider", "settings": {}, "elements": []},
]}]


class FalsoSite:
    """O mínimo do wpel.Site para os comandos locais, numa pasta temporária com git."""
    def __init__(self, pasta):
        self.pasta, self.url = pasta, "https://exemplo.invalid"
        self.conteudo = os.path.join(pasta, "conteudo")
        self.backup = os.path.join(pasta, "backup")
        wpel.salvar(self.arq("pages", 7), {"id": 7, "slug": "inicio", "status": "publish", "template": "", "title": "Início"})
        wpel.salvar(self.arq_el(7), PAGINA)
        subprocess.run(["git", "-C", pasta, "init", "-q"], check=True)

    arq = wpel.Site.arq
    arq_el = wpel.Site.arq_el
    achar = wpel.Site.achar
    git = wpel.Site.git


class TesteWpel(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.s = FalsoSite(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_campos_em_ordem(self):
        c = [(w, k) for w, k, _ in wpel.campos(PAGINA)]
        self.assertEqual(c, [("heading", "title"), ("text-editor", "editor"), ("button", "text"), ("button", "link.url")])

    def test_achar_por_slug_e_id(self):
        self.assertEqual(self.s.achar("inicio"), ("pages", 7))
        self.assertEqual(self.s.achar("7"), ("pages", 7))

    def test_mudar_texto_embrulha_em_paragrafo_e_escapa(self):
        wpel.mudar(self.s, "inicio", "2", "Novo <texto> & mais")
        dados = wpel.ler(self.s.arq_el(7))
        self.assertEqual(dados[0]["elements"][1]["settings"]["editor"], "<p>Novo &lt;texto&gt; &amp; mais</p>")

    def test_mudar_link(self):
        wpel.mudar(self.s, "inicio", "4", "https://exemplo.invalid/contato")
        dados = wpel.ler(self.s.arq_el(7))
        self.assertEqual(dados[0]["elements"][2]["settings"]["link"]["url"], "https://exemplo.invalid/contato")

    def test_campo_inexistente_para(self):
        with self.assertRaises(SystemExit):
            wpel.mudar(self.s, "inicio", "99", "x")

    def test_ids_novos_unicos(self):
        copia = json.loads(json.dumps(PAGINA))
        for el in copia:
            wpel.ids_novos(el)
        ids = []
        def andar(els):
            for e in els:
                ids.append(e["id"])
                andar(e["elements"])
        andar(copia)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(len(i) == 7 for i in ids))
        self.assertNotIn("b1", ids)


if __name__ == "__main__":
    unittest.main(verbosity=2)
