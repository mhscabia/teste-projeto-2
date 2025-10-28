from .ll1 import GRAMMAR, TERMINALS, get_first_sets, get_follow_sets, build_parsing_table

class AnalisadorSintatico:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.first_sets = get_first_sets(GRAMMAR, TERMINALS)
        self.follow_sets = get_follow_sets(GRAMMAR, self.first_sets, TERMINALS)
        self.parsing_table = build_parsing_table(GRAMMAR, self.first_sets, self.follow_sets)
        self.ast_stack = []

    def parse(self):
        stack = ['$', 'programa']

        while stack:
            top_of_stack = stack[-1]
            current_token = self.tokens[self.pos] if self.pos < len(self.tokens) else ('$', '')

            if top_of_stack.startswith('#'):
                self.execute_action(top_of_stack)
                stack.pop()
                continue

            if top_of_stack in TERMINALS or top_of_stack == '$':
                if top_of_stack == current_token[0] or (top_of_stack == '$' and current_token[0] == '$'):
                    stack.pop()
                    if top_of_stack not in ['PARENTESES_ABRE', 'PARENTESES_FECHA', '$']:
                        if top_of_stack == 'NUMERO':
                            self.ast_stack.append(('numero', current_token[1]))
                        elif top_of_stack == 'IDENTIFICADOR':
                            self.ast_stack.append(('identificador', current_token[1]))
                        elif top_of_stack == 'OPERADOR':
                            self.ast_stack.append(('operador', current_token[1]))
                    self.pos += 1
                else:
                    raise Exception(f"Erro sintático: esperado {top_of_stack} mas encontrou {current_token[0]}")
            else:  # Non-terminal
                production = self.parsing_table.get(top_of_stack, {}).get(current_token[0])
                if production:
                    stack.pop()
                    if production != ['epsilon']:
                        for symbol in reversed(production):
                            stack.append(symbol)
                else:
                    raise Exception(f"Erro sintático: entrada inesperada {current_token[0]} para o não-terminal {top_of_stack}")
        
        return ('programa', self.ast_stack)

    def execute_action(self, action):
        if action == '#make_expr':
            op = self.ast_stack.pop()
            op2 = self.ast_stack.pop()
            op1 = self.ast_stack.pop()
            self.ast_stack.append(('expr', op1, op2, op))
        elif action == '#make_attr':
            nome = self.ast_stack.pop()
            valor = self.ast_stack.pop()
            self.ast_stack.append(('attr', valor, nome))
        elif action == '#make_call':
            nome = self.ast_stack.pop()
            self.ast_stack.append(('call', nome))
        elif action == '#make_res':
            indice = self.ast_stack.pop()
            self.ast_stack.append(('res', indice))
        elif action == '#make_if':
            then_body = self.ast_stack.pop()
            cond = self.ast_stack.pop()
            self.ast_stack.append(('if', cond, then_body))
        elif action == '#make_if_else':
            else_body = self.ast_stack.pop()
            then_body = self.ast_stack.pop()
            cond = self.ast_stack.pop()
            self.ast_stack.append(('if', cond, then_body, else_body))
        elif action == '#make_loop':
            body = self.ast_stack.pop()
            cond = self.ast_stack.pop()
            self.ast_stack.append(('loop', cond, body))
        elif action == '#make_log_expr':
            op = self.ast_stack.pop()
            op2 = self.ast_stack.pop()
            op1 = self.ast_stack.pop()
            self.ast_stack.append(('expressao_logica', op1, op2, op))
