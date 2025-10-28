def _format_arvore(arvore, nivel=0):
    if not isinstance(arvore, tuple):
        return str(arvore)

    resultado = ""
    if nivel > 0:
        resultado += "\n" + "  " * nivel

    resultado += f"({arvore[0]}"
    for i in range(1, len(arvore)):
        resultado += " " + _format_arvore(arvore[i], nivel + 1)
    resultado += ")"
    return resultado

def gerar_gramatica_atributos():
    gramatica = """
# Gramática de Atributos

## Expressão

<expressao> ::= <operando1> <operando2> <operador>

- **Regra de Tipo:** O tipo da expressão é determinado pela promoção de tipo dos operandos. Se um dos operandos for 'real', o resultado é 'real'. Caso contrário, é 'int'.
- **Regra de Valor:** O valor da expressão é o resultado da operação aplicada aos valores dos operandos.

## Atribuição

<atribuicao> ::= <valor> <nome_memoria>

- **Regra de Tipo:** O tipo da memória é o tipo do valor.
- **Regra de Valor:** O valor da memória é o valor do operando.

## Chamada de Memória

<chamada_mem> ::= <nome_memoria>

- **Regra de Tipo:** O tipo da chamada é o tipo da memória.
- **Regra de Valor:** O valor da chamada é o valor da memória.

## Chamada RES

<chamada_res> ::= <indice>

- **Regra de Tipo:** O tipo da chamada é 'real'.
- **Regra de Valor:** O valor da chamada é o valor do resultado no índice especificado.

"""
    with open("relatorios/gramatica_atributos.md", "w", encoding="utf-8") as f:
        f.write(gramatica)

def gerar_relatorio_julgamento_tipos(arvore_atribuida):
    with open("relatorios/julgamento_tipos.md", "w", encoding="utf-8") as f:
        f.write("# Relatório de Julgamento de Tipos\n\n")
        for no in arvore_atribuida[1]:
            f.write(f"- `{_format_arvore(no)}`: Tipo inferido: **{no[0]}**\n")

def gerar_relatorio_erros_semanticos(erros):
    with open("relatorios/erros_semanticos.md", "w", encoding="utf-8") as f:
        if not erros:
            f.write("Nenhum erro semântico encontrado.")
        else:
            f.write("# Relatório de Erros Semânticos\n\n")
            for erro in erros:
                f.write(f"- {erro}\n")

def gerar_arvore_sintatica_atribuida(arvore_atribuida):
    with open("relatorios/arvore_sintatica_atribuida.md", "w", encoding="utf-8") as f:
        f.write("# Árvore Sintática Atribuída\n\n")
        f.write(f"```\n{_format_arvore(arvore_atribuida)}\n```")
