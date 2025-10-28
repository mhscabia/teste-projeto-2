import unittest
from analisador_sintatico.analisador import AnalisadorSintatico
from analisador_lexico.analisador import parse_expressao
from .analisador import AnalisadorSemantico

class TestAnalisadorSemantico(unittest.TestCase):

    def test_expressao_simples(self):
        tokens = parse_expressao("(1 2 +)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador = AnalisadorSemantico()
        analisador.analisar(arvore)
        self.assertEqual(analisador.resultados[-1], 3)

    def test_atribuicao(self):
        tokens = parse_expressao("(10 MEM)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador = AnalisadorSemantico()
        analisador.analisar(arvore)
        self.assertEqual(analisador.memoria['MEM'], ('int', 10))

    def test_chamada_mem(self):
        analisador = AnalisadorSemantico()
        analisador.memoria['MEM'] = ('int', 10)
        tokens = parse_expressao("(MEM)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador.analisar(arvore)
        # O resultado da chamada de memória não é armazenado em self.resultados
        # Apenas o valor é retornado. Para testar, precisamos de uma expressão.
        tokens = parse_expressao("(MEM 2 +)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador.analisar(arvore)
        self.assertEqual(analisador.resultados[-1], 12)


    def test_chamada_res(self):
        analisador = AnalisadorSemantico()
        tokens = parse_expressao("(1 2 +)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador.analisar(arvore)

        tokens = parse_expressao("(0 RES)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador.analisar(arvore)
        self.assertEqual(analisador.resultados[-1], 3)

    def test_erro_identificador_nao_declarado(self):
        tokens = parse_expressao("(A)")
        parser = AnalisadorSintatico(tokens)
        arvore = parser.parse()
        analisador = AnalisadorSemantico()
        with self.assertRaises(Exception):
            analisador.analisar(arvore)

if __name__ == '__main__':
    unittest.main()
