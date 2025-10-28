def estado_inicial(char, tokens, token_atual):
    if char.isspace():
        return "inicial", token_atual
    elif char.isdigit():
        return "numero", token_atual + char
    elif char.isalpha():
        return "identificador", token_atual + char
    elif char in "+-*/%^()|":
        if char == '(':
            tokens.append(("PARENTESES_ABRE", char))
        elif char == ')':
            tokens.append(("PARENTESES_FECHA", char))
        else:
            tokens.append(("OPERADOR", char))
        return "inicial", ""
    else:
        return "erro", token_atual + char

def estado_numero(char, tokens, token_atual, ponto_visto):
    if char.isdigit():
        return "numero", token_atual + char, ponto_visto
    elif char == '.':
        if ponto_visto:
            return "erro", token_atual + char, ponto_visto
        else:
            return "numero", token_atual + char, True
    elif char.isspace() or char in "+-*/%^()|":
        tokens.append(("NUMERO", token_atual))
        if char in "+-*/%^()":
            if char == '(':
                tokens.append(("PARENTESES_ABRE", char))
            elif char == ')':
                tokens.append(("PARENTESES_FECHA", char))
            else:
                tokens.append(("OPERADOR", char))
        return "inicial", "", False
    else:
        return "erro", token_atual + char, ponto_visto

def estado_identificador(char, tokens, token_atual):
    if char.isalnum():
        return "identificador", token_atual + char
    elif char.isspace() or char in "+-*/%^()":
        token_upper = token_atual.upper()
        if token_upper == "RES":
            tokens.append(("KEYWORD_RES", token_upper))
        elif token_upper == "EXPR":
            tokens.append(("KEYWORD_EXPR", token_upper))
        elif token_upper == "ATTR":
            tokens.append(("KEYWORD_ATTR", token_upper))
        elif token_upper == "CALL":
            tokens.append(("KEYWORD_CALL", token_upper))
        elif token_upper == "IF":
            tokens.append(("KEYWORD_IF", token_upper))
        elif token_upper == "LOOP":
            tokens.append(("KEYWORD_LOOP", token_upper))
        else:
            tokens.append(("IDENTIFICADOR", token_upper))
        
        if char in "+-*/%^()":
            if char == '(':
                tokens.append(("PARENTESES_ABRE", char))
            elif char == ')':
                tokens.append(("PARENTESES_FECHA", char))
            else:
                tokens.append(("OPERADOR", char))
        return "inicial", ""
    else:
        return "erro", token_atual + char

def parse_expressao(linha):
    tokens = []
    token_atual = ""
    estado = "inicial"
    ponto_visto = False

    for char in linha:
        if estado == "inicial":
            estado, token_atual = estado_inicial(char, tokens, token_atual)
        elif estado == "numero":
            estado, token_atual, ponto_visto = estado_numero(char, tokens, token_atual, ponto_visto)
        elif estado == "identificador":
            estado, token_atual = estado_identificador(char, tokens, token_atual)
        elif estado == "erro":
            tokens.append(("ERRO", token_atual + char))
            token_atual = ""
            estado = "inicial"

    if token_atual:
        if estado == "numero":
            tokens.append(("NUMERO", token_atual))
        elif estado == "identificador":
            token_upper = token_atual.upper()
            if token_upper == "RES":
                tokens.append(("KEYWORD_RES", token_upper))
            elif token_upper == "EXPR":
                tokens.append(("KEYWORD_EXPR", token_upper))
            elif token_upper == "ATTR":
                tokens.append(("KEYWORD_ATTR", token_upper))
            elif token_upper == "CALL":
                tokens.append(("KEYWORD_CALL", token_upper))
            elif token_upper == "IF":
                tokens.append(("KEYWORD_IF", token_upper))
            elif token_upper == "LOOP":
                tokens.append(("KEYWORD_LOOP", token_upper))
            else:
                tokens.append(("IDENTIFICADOR", token_upper))
        elif estado == "erro":
            tokens.append(("ERRO", token_atual))

    return tokens