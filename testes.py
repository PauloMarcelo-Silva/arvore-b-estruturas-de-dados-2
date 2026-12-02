import unittest
from arvore_b import ArvoreB


class TestesArvoreB(unittest.TestCase):

    def setUp(self):
        self.arvore = ArvoreB(grau_minimo=2)

    def test_insercao_e_busca(self):
        valores = [10, 20, 5, 6, 12, 30, 7, 17]
        for valor in valores:
            self.arvore.inserir(valor)

        for valor in valores:
            self.assertTrue(self.arvore.buscar(valor))

    def test_valor_inexistente(self):
        self.arvore.inserir(10)
        self.arvore.inserir(20)
        self.assertFalse(self.arvore.buscar(99))

    def test_percurso_ordenado(self):
        valores = [30, 10, 20, 5, 15, 25]
        for valor in valores:
            self.arvore.inserir(valor)

        self.assertEqual(self.arvore.percorrer(), [5, 10, 15, 20, 25, 30])

    def test_nao_permite_duplicados(self):
        self.arvore.inserir(10)
        self.arvore.inserir(10)
        self.assertEqual(self.arvore.percorrer(), [10])

    def test_muitas_insercoes(self):
        valores = list(range(1, 101))
        for valor in valores:
            self.arvore.inserir(valor)

        self.assertEqual(self.arvore.percorrer(), valores)
        for valor in valores:
            self.assertTrue(self.arvore.buscar(valor))

    def test_grau_minimo_invalido(self):
        with self.assertRaises(ValueError):
            ArvoreB(grau_minimo=1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
