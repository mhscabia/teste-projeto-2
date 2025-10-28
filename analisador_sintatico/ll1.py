GRAMMAR = {
    'programa': [['declaracao', 'programa'], ['epsilon']],
    'declaracao': [
        ['PARENTESES_ABRE', 'tipo_declaracao', 'PARENTESES_FECHA']
    ],
    'tipo_declaracao': [
        ['KEYWORD_EXPR', 'operando', 'operando', 'OPERADOR', '#make_expr'],
        ['KEYWORD_ATTR', 'operando', 'IDENTIFICADOR', '#make_attr'],
        ['KEYWORD_CALL', 'IDENTIFICADOR', '#make_call'],
        ['KEYWORD_RES', 'NUMERO', '#make_res'],
        ['KEYWORD_IF', 'expressao_logica', 'expressao', '#make_if'],
        ['KEYWORD_IF', 'expressao_logica', 'expressao', 'expressao', '#make_if_else'],
        ['KEYWORD_LOOP', 'expressao_logica', 'expressao', '#make_loop']
    ],
    'expressao': [['declaracao']],
    'operando': [['NUMERO'], ['IDENTIFICADOR'], ['expressao']],
    'expressao_logica': [['PARENTESES_ABRE', 'operando', 'operando', 'operador_logico', 'PARENTESES_FECHA', '#make_log_expr']],
    'operador_logico': [['>'], ['<'], ['>='], ['<='], ['=='], ['!=']]
}

TERMINALS = {
    'PARENTESES_ABRE', 'PARENTESES_FECHA', 'NUMERO', 'IDENTIFICADOR', 'OPERADOR',
    'COMANDO', '+', '-', '*', '/', '|', '%', '^', '>', '<', '>=', '<=', '==', '!=',
    'epsilon', 'KEYWORD_EXPR', 'KEYWORD_ATTR', 'KEYWORD_CALL', 'KEYWORD_RES',
    'KEYWORD_IF', 'KEYWORD_LOOP', '#make_expr', '#make_attr', '#make_call',
    '#make_res', '#make_if', '#make_if_else', '#make_loop', '#make_log_expr'
}

def get_first_sets(grammar, terminals):
    first = {non_terminal: set() for non_terminal in grammar}

    while True:
        updated = False
        for non_terminal, productions in grammar.items():
            for production in productions:
                first_of_production = get_first_of_sequence(production, first, terminals)
                if not first_of_production.issubset(first[non_terminal]):
                    first[non_terminal].update(first_of_production)
                    updated = True
        if not updated:
            break
    return first

def get_first_of_sequence(sequence, first, terminals):
    if not sequence:
        return {'epsilon'}

    first_of_seq = set()
    for symbol in sequence:
        if symbol in terminals:
            first_of_seq.add(symbol)
            return first_of_seq
        
        first_of_symbol = first[symbol]
        first_of_seq.update(first_of_symbol - {'epsilon'})
        if 'epsilon' not in first_of_symbol:
            return first_of_seq
    
    first_of_seq.add('epsilon')
    return first_of_seq

def get_follow_sets(grammar, first, terminals):
    follow = {non_terminal: set() for non_terminal in grammar}
    start_symbol = list(grammar.keys())[0]
    follow[start_symbol].add('$')

    while True:
        updated = False
        for non_terminal, productions in grammar.items():
            for production in productions:
                for i, symbol in enumerate(production):
                    if symbol in terminals:
                        continue

                    rest_of_production = production[i+1:]
                    first_of_rest = get_first_of_sequence(rest_of_production, first, terminals)

                    if not (first_of_rest - {'epsilon'}).issubset(follow[symbol]):
                        follow[symbol].update(first_of_rest - {'epsilon'})
                        updated = True

                    if 'epsilon' in first_of_rest or not rest_of_production:
                        if not follow[non_terminal].issubset(follow[symbol]):
                            follow[symbol].update(follow[non_terminal])
                            updated = True
        if not updated:
            break
    return follow

def build_parsing_table(grammar, first, follow):
    table = {}
    for non_terminal, productions in grammar.items():
        table[non_terminal] = {}
        for production in productions:
            first_of_production = get_first_of_sequence(production, first, set(TERMINALS))
            for terminal in first_of_production - {'epsilon'}:
                if terminal in table[non_terminal]:
                    # Handle known conflicts, e.g., if-else
                    if non_terminal == 'tipo_declaracao' and terminal == 'KEYWORD_IF':
                        # Prefer the longer production for if-else
                        if len(production) > len(table[non_terminal][terminal]):
                            table[non_terminal][terminal] = production
                    else:
                        raise Exception(f"Conflict in parsing table at ({non_terminal}, {terminal})")
                else:
                    table[non_terminal][terminal] = production
            
            if 'epsilon' in first_of_production:
                for terminal in follow[non_terminal]:
                    if terminal in table[non_terminal]:
                        raise Exception(f"Conflict in parsing table at ({non_terminal}, {terminal})")
                    table[non_terminal][terminal] = production
    return table