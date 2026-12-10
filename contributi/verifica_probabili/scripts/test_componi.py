"""Test di componi.py. Uso, dalla radice del repository:

    python3 -m unittest contributi/verifica_probabili/scripts/test_componi.py

I test su main() copiano contributi/verifica_probabili e risultati/ in una cartella temporanea e rompono la copia.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.abspath(os.path.join(QUI, "..", "..", ".."))
sys.path.insert(0, QUI)
import componi  # noqa: E402

ABROGATA = {"categoria": "rinvio_a_norma_abrogata"}
NORMA_OK = {"esito_bersaglio": "abrogato", "nota_coincide": "si"}
COMMA_OK = {"esito_comma": "confermato_comma", "clausola_modifica": "no"}
CLAUSOLA = {"clausola": "d.lgs. 1/2000, art. 1, comma 1", "riscontro": "x", "aperto": ""}


class PropostaPer(unittest.TestCase):
    def test_senza_clausola_resta_certo(self):
        self.assertEqual(componi.proposta_per(ABROGATA, "confermato", NORMA_OK, COMMA_OK, None)[0], "certo")

    def test_clausola_senza_condizioni_aperte(self):
        p, m = componi.proposta_per(ABROGATA, "confermato", NORMA_OK, COMMA_OK, None, clausola=CLAUSOLA)
        self.assertEqual(p, "salvato_da_clausola")
        self.assertIn(CLAUSOLA["clausola"], m)

    def test_clausola_con_condizione_aperta(self):
        c = dict(CLAUSOLA, aperto="vale solo per le leggi")
        p, m = componi.proposta_per(ABROGATA, "confermato", NORMA_OK, COMMA_OK, None, clausola=c)
        self.assertEqual(p, "probabile")
        self.assertIn("clausola di corrispondenza", m)
        self.assertIn("vale solo per le leggi", m)

    def test_clausola_di_modifica_vince(self):
        comma = dict(COMMA_OK, clausola_modifica="si")
        p, _ = componi.proposta_per(ABROGATA, "confermato", NORMA_OK, comma, None, clausola=CLAUSOLA)
        self.assertEqual(p, "probabile")

    def test_non_confermato_resta_superato(self):
        p, _ = componi.proposta_per(ABROGATA, "non_confermato", NORMA_OK, COMMA_OK, None, clausola=CLAUSOLA)
        self.assertEqual(p, "superato")


class Main(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        os.makedirs(os.path.join(self.tmp, "contributi"))
        shutil.copytree(os.path.join(RADICE, "contributi/verifica_probabili"),
                        os.path.join(self.tmp, "contributi/verifica_probabili"))
        shutil.copytree(os.path.join(RADICE, "risultati"), os.path.join(self.tmp, "risultati"))
        self.tsv = os.path.join(self.tmp, "contributi/verifica_probabili/clausole_corrispondenza.tsv")
        with open(self.tsv, encoding="utf-8") as f:
            self.righe = f.read().splitlines()

    def esegui(self):
        return subprocess.run([sys.executable, os.path.join(QUI, "componi.py"), self.tmp],
                              capture_output=True, text=True)

    def fallisce(self, testo):
        r = self.esegui()
        self.assertNotEqual(r.returncode, 0)
        self.assertIn(testo, r.stderr)

    def scrivi(self, righe):
        with open(self.tsv, "w", encoding="utf-8") as f:
            f.write("\n".join(righe) + "\n")

    def test_file_originale_passa(self):
        r = self.esegui()
        self.assertEqual(r.returncode, 0, r.stderr)
        for riga in ("certo 466", "salvato_da_clausola 68", "probabile 59", "superato 11"):
            self.assertIn(riga + "\n", r.stdout)
        with open(os.path.join(RADICE, "contributi/verifica_probabili/verifica.csv"), encoding="utf-8") as a, \
                open(os.path.join(self.tmp, "contributi/verifica_probabili/verifica.csv"), encoding="utf-8") as b:
            self.assertEqual(a.read(), b.read(), "verifica.csv non è aggiornato: rilanciare componi.py")

    def test_id_ripetuto(self):
        self.scrivi(self.righe + [self.righe[1]])
        self.fallisce("id ripetuti")

    def test_id_che_non_e_un_rinvio_a_norma_abrogata(self):
        self.scrivi(self.righe + ["E00803" + self.righe[1][6:]])
        self.fallisce("E00803")

    def test_riga_corta(self):
        campi = self.righe[1].split("\t")
        self.scrivi(self.righe + ["\t".join(["E00462"] + campi[1:3])])
        self.fallisce("riga incompleta")

    def test_colonna_vuota(self):
        campi = self.righe[1].split("\t")
        campi[-1] = " "
        self.scrivi([self.righe[0], "\t".join(campi)] + self.righe[2:])
        self.fallisce("riga incompleta")

    def test_colonna_in_piu(self):
        self.scrivi([self.righe[0], self.righe[1] + "\textra"] + self.righe[2:])
        self.fallisce("colonne in più")

    def test_rinvio_gia_certo_nella_v1(self):
        self.scrivi(self.righe + ["E00399" + self.righe[1][6:]])
        self.fallisce("E00399")

    def test_riga_scavalcata_da_un_controllo_precedente(self):
        # E00584 sta in una clausola di modifica (domanda 1): la riga non decide la proposta.
        self.scrivi(self.righe + ["E00584" + self.righe[1][6:]])
        self.fallisce("non decide la proposta")


if __name__ == "__main__":
    unittest.main()
