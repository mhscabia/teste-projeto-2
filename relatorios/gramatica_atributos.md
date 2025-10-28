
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

