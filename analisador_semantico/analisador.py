class AnalisadorSemantico:
    def __init__(self):
        self.memoria = {}
        self.resultados = []
        self.erros = []

    def analisar(self, arvore):
        if not arvore or not isinstance(arvore, tuple):
            return None

        tipo_no = arvore[0]

        if tipo_no == 'programa':
            arvore_atribuida = [self.analisar(declaracao) for declaracao in arvore[1]]
            return ('programa', arvore_atribuida)
        elif tipo_no == 'expr':
            return self.analisar_expressao(arvore)
        elif tipo_no == 'attr':
            return self.analisar_atribuicao(arvore)
        elif tipo_no == 'call':
            return self.analisar_chamada_mem(arvore)
        elif tipo_no == 'res':
            return self.analisar_chamada_res(arvore)
        elif tipo_no == 'numero':
            if '.' in arvore[1]:
                return ('real', float(arvore[1]))
            else:
                return ('int', int(arvore[1]))
        elif tipo_no == 'identificador':
            return self.analisar_identificador(arvore)
        elif tipo_no == 'if':
            return self.analisar_if(arvore)
        elif tipo_no == 'loop':
            return self.analisar_loop(arvore)
        elif tipo_no == 'expressao_logica':
            return self.analisar_expressao_logica(arvore)
        else:
            return None

    def analisar_expressao_logica(self, arvore):
        op1_atribuido = self.analisar(arvore[1])
        op2_atribuido = self.analisar(arvore[2])
        operador = arvore[3][1]

        if not op1_atribuido or not op2_atribuido:
            self.erros.append("Expressão lógica mal formada")
            return ('erro', None)

        tipo_op1, valor_op1 = op1_atribuido
        tipo_op2, valor_op2 = op2_atribuido

        if operador == '>':
            resultado = valor_op1 > valor_op2
        elif operador == '<':
            resultado = valor_op1 < valor_op2
        elif operador == '>=':
            resultado = valor_op1 >= valor_op2
        elif operador == '<=':
            resultado = valor_op1 <= valor_op2
        elif operador == '==':
            resultado = valor_op1 == valor_op2
        elif operador == '!=':
            resultado = valor_op1 != valor_op2
        else:
            self.erros.append(f"Operador lógico inválido: {operador}")
            return ('erro', None)

        return ('booleano', resultado)

    def analisar_expressao(self, arvore):
        op1_atribuido = self.analisar(arvore[1])
        op2_atribuido = self.analisar(arvore[2])
        operador = arvore[3][1]
        
        if not op1_atribuido or not op2_atribuido:
            self.erros.append("Expressão mal formada")
            return ('erro', None)

        tipo_op1, valor_op1 = op1_atribuido
        tipo_op2, valor_op2 = op2_atribuido

        if tipo_op1 == 'booleano' or tipo_op2 == 'booleano':
            self.erros.append(f"Operação aritmética com booleano não é permitida.")
            return ('erro', None)

        if operador == '+':
            resultado = valor_op1 + valor_op2
        elif operador == '-':
            resultado = valor_op1 - valor_op2
        elif operador == '*':
            resultado = valor_op1 * valor_op2
        elif operador == '/':
            if tipo_op1 != 'int' or tipo_op2 != 'int':
                self.erros.append("Operador '/' só pode ser usado com inteiros")
                return ('erro', None)
            if valor_op2 == 0:
                self.erros.append("Divisão por zero")
                return ('erro', None)
            resultado = valor_op1 // valor_op2
        elif operador == '|':
            if valor_op2 == 0:
                self.erros.append("Divisão por zero")
                return ('erro', None)
            resultado = valor_op1 / valor_op2
        elif operador == '%':
            if tipo_op1 != 'int' or tipo_op2 != 'int':
                self.erros.append("Operador '%' só pode ser usado com inteiros")
                return ('erro', None)
            resultado = valor_op1 % valor_op2
        elif operador == '^':
            if tipo_op2 != 'int':
                self.erros.append("Expoente da potenciação deve ser inteiro")
                return ('erro', None)
            resultado = valor_op1 ** valor_op2
        else:
            self.erros.append(f"Operador inválido: {operador}")
            return ('erro', None)

        self.resultados.append(resultado)

        if tipo_op1 == 'real' or tipo_op2 == 'real' or operador == '|':
            return ('real', resultado)
        else:
            return ('int', resultado)

    def analisar_atribuicao(self, arvore):
        valor_atribuido = self.analisar(arvore[1])
        nome_memoria = arvore[2][1]

        if not valor_atribuido:
            self.erros.append("Atribuição mal formada")
            return ('erro', None)

        tipo, valor = valor_atribuido
        if tipo == 'booleano':
            self.erros.append("Não é possível armazenar um booleano na memória")
            return ('erro', None)

        self.memoria[nome_memoria] = (tipo, valor)
        return ('atribuicao', valor_atribuido, arvore[2])

    def analisar_chamada_mem(self, arvore):
        nome_memoria = arvore[1][1]
        if nome_memoria in self.memoria:
            tipo, valor = self.memoria[nome_memoria]
            return (tipo, valor)
        else:
            self.erros.append(f"Memória não inicializada: {nome_memoria}")
            return ('erro', None)

    def analisar_chamada_res(self, arvore):
        indice_atribuido = self.analisar(arvore[1])
        if not indice_atribuido:
            self.erros.append("Chamada RES mal formada")
            return ('erro', None)

        indice = int(indice_atribuido[1])
        if indice < len(self.resultados):
            valor = self.resultados[-(indice + 1)]
            return ('real', valor)
        else:
            self.erros.append(f"Índice RES inválido: {indice}")
            return ('erro', None)

    def analisar_identificador(self, arvore):
        nome_identificador = arvore[1]
        if nome_identificador in self.memoria:
            tipo, valor = self.memoria[nome_identificador]
            return (tipo, valor)
        else:
            self.erros.append(f"Identificador não declarado: {nome_identificador}")
            return ('erro', None)

    def analisar_if(self, arvore):
        condicao_atribuida = self.analisar(arvore[1])
        corpo_if_atribuido = self.analisar(arvore[2])

        if condicao_atribuida[0] != 'booleano':
            self.erros.append("A condição do if deve ser uma expressão booleana")
            return ('erro', None)

        if len(arvore) > 3: # if-else
            corpo_else_atribuido = self.analisar(arvore[3])
            if condicao_atribuida[1]:
                return corpo_if_atribuido
            else:
                return corpo_else_atribuido
        else: # if
            if condicao_atribuida[1]:
                return corpo_if_atribuido
            else:
                return ('vazio', None)

    def analisar_loop(self, arvore):
        condicao_atribuida = self.analisar(arvore[1])
        corpo_loop_atribuido = self.analisar(arvore[2])

        if condicao_atribuida[0] != 'booleano':
            self.erros.append("A condição do loop deve ser uma expressão booleana")
            return ('erro', None)

        # Apenas análise semântica, não executa o loop
        return ('loop', condicao_atribuida, corpo_loop_atribuido)
