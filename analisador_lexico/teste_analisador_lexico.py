import unittest
from .analisador import parse_expressao

class TestAnalisadorLexico(unittest.TestCase):

    def test_numeros(self):
        self.assertEqual(parse_expressao("123"), [('NUMERO', '123')])
        self.assertEqual(parse_expressao("123.45"), [('NUMERO', '123.45')])

    def test_operadores(self):
        self.assertEqual(parse_expressao("+"), [('OPERADOR', '+')])
        self.assertEqual(parse_expressao("-"), [('OPERADOR', '-')])
        self.assertEqual(parse_expressao("*"), [('OPERADOR', '*')])
        self.assertEqual(parse_expressao("/"), [('OPERADOR', '/')])
        self.assertEqual(parse_expressao("%"), [('OPERADOR', '%')])
        self.assertEqual(parse_expressao("^"), [('OPERADOR', '^')])

    def test_parenteses(self):
        self.assertEqual(parse_expressao("("), [('PARENTESES_ABRE', '(')])
        self.assertEqual(parse_expressao(")"), [('PARENTESES_FECHA', ')')])

    def test_identificadores(self):
        self.assertEqual(parse_expressao("abc"), [('IDENTIFICADOR', 'ABC')])
        self.assertEqual(parse_expressao("VARIAVEL"), [('IDENTIFICADOR', 'VARIAVEL')])

    def test_comandos(self):
        self.assertEqual(parse_expressao("RES"), [('COMANDO', 'RES')])
        self.assertEqual(parse_expressao("MEM"), [('COMANDO', 'MEM')])

    def test_expressao_simples(self):
        self.assertEqual(parse_expressao("(1 2 +)"), [
            ('PARENTESES_ABRE', '('),
            ('NUMERO', '1'),
            ('NUMERO', '2'),
            ('OPERADOR', '+'),
            ('PARENTESES_FECHA', ')')
        ])

    def test_expressao_com_identificadores(self):
        self.assertEqual(parse_expressao("(A B *)"), [
            ('PARENTESES_ABRE', '('),
            ('IDENTIFICADOR', 'A'),
            ('IDENTIFICADOR', 'B'),
            ('OPERADOR', '*'),
            ('PARENTESES_FECHA', ')')
        ])

    def test_expressao_com_comandos(self):
        self.assertEqual(parse_expressao("(1 RES)"), [
            ('PARENTESES_ABRE', '('),
            ('NUMERO', '1'),
            ('COMANDO', 'RES'),
            ('PARENTESES_FECHA', ')')
        ])

    def test_erro(self):
        self.assertEqual(parse_expressao("1.2.3"), [('ERRO', '1.2.3')])
        self.assertEqual(parse_expressao("&"), [('ERRO', '&')])

if __name__ == '__main__':
    unittest.main()
