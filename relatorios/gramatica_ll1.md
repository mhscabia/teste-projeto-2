# Gramática, Conjuntos FIRST e FOLLOW, e Tabela LL(1)

## Gramática

- **programa** -> declaracao programa | epsilon
- **declaracao** -> PARENTESES_ABRE tipo_declaracao PARENTESES_FECHA
- **tipo_declaracao** -> KEYWORD_EXPR operando operando OPERADOR #make_expr | KEYWORD_ATTR operando IDENTIFICADOR #make_attr | KEYWORD_CALL IDENTIFICADOR #make_call | KEYWORD_RES NUMERO #make_res | KEYWORD_IF expressao_logica expressao #make_if | KEYWORD_IF expressao_logica expressao expressao #make_if_else | KEYWORD_LOOP expressao_logica expressao #make_loop
- **expressao** -> declaracao
- **operando** -> NUMERO | IDENTIFICADOR | expressao
- **expressao_logica** -> PARENTESES_ABRE operando operando operador_logico PARENTESES_FECHA #make_log_expr
- **operador_logico** -> > | < | >= | <= | == | !=

## Conjuntos FIRST

- **programa**: {epsilon, PARENTESES_ABRE}
- **declaracao**: {PARENTESES_ABRE}
- **tipo_declaracao**: {KEYWORD_ATTR, KEYWORD_IF, KEYWORD_EXPR, KEYWORD_LOOP, KEYWORD_RES, KEYWORD_CALL}
- **expressao**: {PARENTESES_ABRE}
- **operando**: {IDENTIFICADOR, PARENTESES_ABRE, NUMERO}
- **expressao_logica**: {PARENTESES_ABRE}
- **operador_logico**: {>, ==, !=, >=, <, <=}

## Conjuntos FOLLOW

- **programa**: {$}
- **declaracao**: {#make_loop, >, !=, PARENTESES_ABRE, NUMERO, >=, #make_if, OPERADOR, ==, #make_if_else, IDENTIFICADOR, <, $, <=}
- **tipo_declaracao**: {PARENTESES_FECHA}
- **expressao**: {#make_loop, >, OPERADOR, ==, !=, PARENTESES_ABRE, NUMERO, #make_if_else, IDENTIFICADOR, >=, <, <=, #make_if}
- **operando**: {>, OPERADOR, ==, !=, PARENTESES_ABRE, NUMERO, IDENTIFICADOR, >=, <, <=}
- **expressao_logica**: {PARENTESES_ABRE}
- **operador_logico**: {PARENTESES_FECHA}

## Tabela LL(1)

| | != | #make_attr | #make_call | #make_expr | #make_if | #make_if_else | #make_log_expr | #make_loop | #make_res | $ | % | * | + | - | / | < | <= | == | > | >= | COMANDO | IDENTIFICADOR | KEYWORD_ATTR | KEYWORD_CALL | KEYWORD_EXPR | KEYWORD_IF | KEYWORD_LOOP | KEYWORD_RES | NUMERO | OPERADOR | PARENTESES_ABRE | PARENTESES_FECHA | ^ | epsilon | | |
|---|----|------------|------------|------------|----------|---------------|----------------|------------|-----------|---|---|---|---|---|---|---|----|----|---|----|---------|---------------|--------------|--------------|--------------|------------|--------------|-------------|--------|----------|-----------------|------------------|---|---------|-|
| **programa** |  |  |  |  |  |  |  |  |  | epsilon |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | declaracao programa |  |  |  |  | 
| **declaracao** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | PARENTESES_ABRE tipo_declaracao PARENTESES_FECHA |  |  |  |  | 
| **tipo_declaracao** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | KEYWORD_ATTR operando IDENTIFICADOR #make_attr | KEYWORD_CALL IDENTIFICADOR #make_call | KEYWORD_EXPR operando operando OPERADOR #make_expr | KEYWORD_IF expressao_logica expressao expressao #make_if_else | KEYWORD_LOOP expressao_logica expressao #make_loop | KEYWORD_RES NUMERO #make_res |  |  |  |  |  |  |  | 
| **expressao** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | declaracao |  |  |  |  | 
| **operando** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | IDENTIFICADOR |  |  |  |  |  |  | NUMERO |  | expressao |  |  |  |  | 
| **expressao_logica** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | PARENTESES_ABRE operando operando operador_logico PARENTESES_FECHA #make_log_expr |  |  |  |  | 
| **operador_logico** | != |  |  |  |  |  |  |  |  |  |  |  |  |  |  | < | <= | == | > | >= |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 
