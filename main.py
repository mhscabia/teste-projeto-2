import sys
import json
from analisador_lexico.analisador import parse_expressao
from analisador_sintatico.analisador import AnalisadorSintatico
from analisador_semantico.analisador import AnalisadorSemantico
from analisador_sintatico.ll1 import GRAMMAR, TERMINALS, get_first_sets, get_follow_sets, build_parsing_table
from relatorios.gerador_relatorios import (
    gerar_gramatica_atributos,
    gerar_relatorio_julgamento_tipos,
    gerar_relatorio_erros_semanticos,
    gerar_arvore_sintatica_atribuida,
)


def salvar_arvore_sintatica_json(arvore):
    with open("arvore_sintatica.json", "w", encoding="utf-8") as f:
        json.dump(arvore, f, indent=4)

def salvar_arvore_atribuida_json(arvore):
    with open("arvore_sintatica_atribuida.json", "w", encoding="utf-8") as f:
        json.dump(arvore, f, indent=4)


def gerar_relatorio_ll1(grammar, first, follow, table):
    with open("relatorios/gramatica_ll1.md", "w", encoding="utf-8") as f:
        f.write("# Gramática, Conjuntos FIRST e FOLLOW, e Tabela LL(1)\n\n")
        f.write("## Gramática\n\n")
        for non_terminal, productions in grammar.items():
            f.write(f"- **{non_terminal}** -> {' | '.join([' '.join(p) for p in productions])}\n")
        
        f.write("\n## Conjuntos FIRST\n\n")
        for non_terminal, first_set in first.items():
            f.write(f"- **{non_terminal}**: {{{', '.join(first_set)}}}\n")

        f.write("\n## Conjuntos FOLLOW\n\n")
        for non_terminal, follow_set in follow.items():
            f.write(f"- **{non_terminal}**: {{{', '.join(follow_set)}}}\n")

        f.write("\n## Tabela LL(1)\n\n")
        terminals = sorted(list(TERMINALS | {'$'}))
        f.write("| | " + " | ".join(terminals) + " |\n")
        f.write("|---|" + "--|".join(['-' * len(t) for t in terminals]) + "|\n")
        for non_terminal, row in table.items():
            f.write(f"| **{non_terminal}** | ")
            for terminal in terminals:
                production = row.get(terminal)
                if production:
                    f.write(f"{' '.join(production)}")
                f.write(" | ")
            f.write("\n")

import json

def salvar_arvore_sintatica_json(arvore):
    with open("arvore_sintatica.json", "w", encoding="utf-8") as f:
        json.dump(arvore, f, indent=4)

def salvar_arvore_atribuida_json(arvore):
    with open("arvore_sintatica_atribuida.json", "w", encoding="utf-8") as f:
        json.dump(arvore, f, indent=4)

def main():
    if len(sys.argv) != 2:
        print("Uso: python main.py <arquivo>")
        sys.exit(1)

    caminho_arquivo = sys.argv[1]

    with open(caminho_arquivo, 'r') as arquivo:
        linhas = arquivo.readlines()

    first_sets = get_first_sets(GRAMMAR, TERMINALS)
    follow_sets = get_follow_sets(GRAMMAR, first_sets, TERMINALS)
    parsing_table = build_parsing_table(GRAMMAR, first_sets, follow_sets)
    gerar_relatorio_ll1(GRAMMAR, first_sets, follow_sets, parsing_table)

    todos_tokens = []
    for linha in linhas:
        todos_tokens.extend(parse_expressao(linha.strip()))

    # Análise Sintática
    parser = AnalisadorSintatico(todos_tokens)
    arvore = parser.parse()
    print(f"Árvore Sintática: {arvore}")
    salvar_arvore_sintatica_json(arvore)

    # Análise Semântica
    analisador_semantico = AnalisadorSemantico()
    arvore_atribuida = analisador_semantico.analisar(arvore)
    print(f"Árvore Sintática Atribuída: {arvore_atribuida}")
    salvar_arvore_atribuida_json(arvore_atribuida)
    print(f"Memória: {analisador_semantico.memoria}")
    print(f"Resultados: {analisador_semantico.resultados}")

    # Geração de Relatórios
    gerar_gramatica_atributos()
    gerar_relatorio_julgamento_tipos(arvore_atribuida)
    gerar_relatorio_erros_semanticos(analisador_semantico.erros)
    gerar_arvore_sintatica_atribuida(arvore_atribuida)

    print("Relatórios gerados na pasta 'relatorios'.")

    # Salvar tokens
    with open("tokens.txt", "w", encoding="utf-8") as f:
        for token in todos_tokens:
            f.write(str(token) + "\n")

    # Gerar Assembly

if __name__ == "__main__":
    main()
