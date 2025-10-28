import unittest
from .analisador import AnalisadorSintatico
from analisador_lexico.analisador import parse_expressao

class TestAnalisadorSintatico(unittest.TestCase):

    def test_expressao_simples(self):
        tokens = parse_expressao("(1 2 +)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        self.assertEqual(arvore, ('programa', [('expressao', ('NUMERO', '1'), ('NUMERO', '2'), ('OPERADOR', '+'))]))

    def test_atribuicao(self):
        tokens = parse_expressao("(10 MEM)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        self.assertEqual(arvore, ('programa', [('atribuicao', ('NUMERO', '10'), ('IDENTIFICADOR', 'MEM'))]))

    def test_chamada_res(self):
        tokens = parse_expressao("(1 RES)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        self.assertEqual(arvore, ('programa', [('chamada_res', ('NUMERO', '1'), ('COMANDO', 'RES'))]))

    def test_chamada_mem(self):
        tokens = parse_expressao("(MEM)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        self.assertEqual(arvore, ('programa', [('chamada_mem', ('IDENTIFICADOR', 'MEM'))]))

    def test_expressao_aninhada(self):
        tokens = parse_expressao("((1 2 +) 3 *)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        self.assertEqual(arvore, ('programa', [('expressao', ('expressao', ('NUMERO', '1'), ('NUMERO', '2'), ('OPERADOR', '+')), ('NUMERO', '3'), ('OPERADOR', '*'))]))

    def test_erro_sintatico(self):
        tokens = parse_expressao("(1 2 +)")
        tokens.pop(3)  # Remove o operador
        parser = AnalisadorSintatico(tokens)
        with self.assertRaises(Exception):
            parser.parse()

if __name__ == '__main__':
    unittest.main()