import unittest
from unittest.mock import patch

import main


class Limites(unittest.TestCase):
    def test_limites_inclusivos_aprovam(self):
        self.assertEqual(main.avaliar_peca(95, "azul", 10), [])
        self.assertEqual(main.avaliar_peca(105, "verde", 20), [])

    def test_fora_dos_limites_reprova(self):
        for peso in (94.9, 105.1):
            self.assertEqual(main.avaliar_peca(peso, "azul", 15), [main.MOTIVO_PESO])
        for comprimento in (9.9, 20.1):
            self.assertEqual(main.avaliar_peca(100, "azul", comprimento), [main.MOTIVO_COMPRIMENTO])


class Entrada(unittest.TestCase):
    def test_recusa_valores_invalidos_e_aceita_virgula(self):
        entradas = ["nan", "inf", "-inf", "0", "abc", "98,5"]
        with patch("builtins.input", side_effect=entradas), patch("builtins.print"):
            self.assertEqual(main.ler_numero_positivo("Peso: "), 98.5)


if __name__ == "__main__":
    unittest.main()
