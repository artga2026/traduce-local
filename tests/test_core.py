import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from traducelocal.core import translate, cargar_glosario_csv

class TestTraduceLocal(unittest.TestCase):
    def test_frase_conocida(self):
        self.assertEqual(translate("factura vencida", "es", "it")["traduccion"], "fattura scaduta")
    def test_es_en(self):
        self.assertEqual(translate("envío gratis", "es", "en")["traduccion"], "free shipping")
    def test_it_es(self):
        self.assertEqual(translate("busta paga", "it", "es")["traduccion"], "recibo de sueldo")
    def test_dudosa_marcada(self):
        r = translate("factura xyzabc", "es", "it")
        self.assertIn("[?xyzabc]", r["traduccion"]); self.assertEqual(r["dudosas"], ["xyzabc"])
    def test_frase_larga_primero(self):
        # "factura vencida" gana sobre "factura"
        self.assertNotIn("[?", translate("factura vencida", "es", "en")["traduccion"])
    def test_puntuacion(self):
        self.assertEqual(translate("hola, gracias", "es", "it")["traduccion"], "ciao, grazie")
    def test_glosario_extra(self):
        extra = cargar_glosario_csv("es,it,en\ntaller,officina,workshop\n")
        self.assertEqual(translate("taller", "es", "en", extra)["traduccion"], "workshop")
    def test_idioma_invalido(self):
        with self.assertRaises(ValueError): translate("hola", "es", "fr")

if __name__ == "__main__": unittest.main()
