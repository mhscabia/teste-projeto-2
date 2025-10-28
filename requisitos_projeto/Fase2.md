# Linguagens Formais e Autômatos — Fase 2: Analisador Sintático LL(1)

Este trabalho pode ser realizado em grupos de até **4** alunos. Grupos com mais de 4 membros terão o trabalho anulado. Leia todo este documento antes de começar e siga o seguinte código de ética: você pode discutir as questões com colegas, professores e amigos, consultar livros da disciplina, bibliotecas virtuais ou físicas, e a Internet em geral, em qualquer idioma. Com ou sem o uso de ferramentas de Inteligência Artificial. Contudo, o trabalho é seu e deve ser realizado por você. Plágio resultará na anulação do trabalho.

Os trabalhos entregues serão avaliados por uma ferramenta de Inteligência Artificial, que verificará a originalidade do texto e a autoria do código e o cumprimento de todas as regras de entrega e desenvolvimento. Para isso, o trabalho deve ser entregue em um repositório público no GitHub. O resultado desta avaliação automatizada será a nota base do trabalho, que poderá ser alterada em resultado da prova de autoria (ver seção 10, Section 20.10).

Este é um projeto “Melhorado com o uso de Ferramentas de Inteligência Artificial”. O uso de ferramentas de IA não é apenas permitido, mas incentivado para tarefas específicas. No entanto, seu uso é governado por um princípio fundamental: **Você é o arquiteto e o engenheiro; a Inteligência Artificial é sua assistente. Você mantém total responsabilidade pelo código que envia**.

Você poderá usar as ferramentas de IA para:

- Gerar código repetitivo (_boilerplate_) e arquivos de configuração
- Explicar conceitos complexos e documentação
- Depurar mensagens de erro e sugerir correções
- Escrever testes unitários e documentação
- Otimizar e refatorar código existente
- Fazer _brainstorming_ de ideias de projetos e arquitetura

**Não é permitido**:

- **Envio às Cegas**: Enviar código gerado por uma IA sem revisão, compreensão ou modificação é uma violação da integridade acadêmica. Você deve ser capaz de explicar todo código enviado.
- **Contornar o Aprendizado**: Usar IA para completar os objetivos centrais de aprendizado por você é proibido.
- **Violação de Licenças**: É proibido enviar código que viole políticas de honestidade acadêmica, ou qualquer outra restrição legal.

## 19.1 Objetivo

Pesquisar e praticar conceitos de analisadores léxico e sintático para desenvolver um programa em Python, C, ou **C++**. O objetivo é complementar o material de aula, aprimorando sua formação acadêmica e profissional por meio da construção de um _parser_ [LL(1)] para a linguagem descrita neste documento, utilizando como entrada o vetor de _tokens_ gerado na Fase 1.

## 19.2 Descrição do Trabalho

Desenvolver um programa capaz de:

- Ler um arquivo de texto com código-fonte na linguagem especificada (uma expressão ou declaração por linha)
- Utilizar o _string_ de _tokens_ (gerado pelo analisador léxico da Fase 1) como entrada do analisador sintático
- Implementar um analisador sintático descendente recursivo do tipo LL(1) para validar estrutura de código
- Gerar a árvore sintática para cada expressão válida
- Implementar estruturas de controle (decisão e laços) mantendo notação polonesa reversa
- Detectar e reportar erros sintáticos claros e informativos

Nesta fase, não é necessário gerar código Assembly.

### 19.2.1 Características da Linguagem

Declarações continuam em notação polonesa reversa (RPN):

- Formato: `(A B op)`, onde `A` e `B` são operandos (reais ou inteiros, ou referências à memória) e `op` é operador aritmético ou _keyword_.

**Operadores suportados**:

- Adição: `+` — `(A B +)`
- Subtração: `-` — `(A B -)`
- Multiplicação: `*` — `(A B *)`
- Divisão Real: `|` — `(A B |)`
- Divisão Inteira: `/` — `(A B /)` (para inteiros)
- Resto: `%` — `(A B %)`
- Potenciação: `^` — `(A B ^)` (onde `B` é inteiro positivo)

**Precisão Numérica**:

- 8 bits: 16 bits (IEEE 754) — meia precisão;
- 16 bits: 32 bits (IEEE 754) — simples;
- 32 bits: 64 bits (IEEE 754) — dupla;
- 64 bits: 128 bits (IEEE 754) — quádrupla.

_Divisão inteira e resto são apenas para inteiros._
_Expressões podem ser aninhadas sem limite._

Exemplos:

- `(A (C D *) +)`
- `((A B %) (D E *) /)`
- `((A B +) (C D *) |)`

Nestes exemplos, `A`, `B`, `C`, `D`, e `E` podem ser números literais ou memórias.

### 19.2.2 Comandos Especiais

Mantidos da fase anterior:

- `(N RES)`: Retorna resultado da expressão N linhas anteriores (`N` inteiro não-negativo)
- `(V MEM)`: Armazena valor real `V` em memória `MEM`
- `(MEM)`: Retorna valor armazenado em `MEM`, ou `0` se não inicializada

Regras de escopo:

- Cada arquivo = escopo independente de memória
- `MEM` = qualquer conjunto de letras maiúsculas
- `RES` é uma _keyword_

### 19.2.3 Novas Estruturas: Decisão e Laços

O grupo deve documentar sintaxe para decisão e laços. Devem ser entre parênteses e pós-fixados.

## 19.3 Analisador Sintático (_parser_ LL(1))

Implementação: _parser_ descendente recursivo tipo LL(1).

### 19.3.1 Gramática LL(1)

Definir regras de produção para:

- Expressões aritméticas em RPN
- Comandos especiais (`RES`, `MEM`)
- Estruturas de controle (decisão, laços)
- Tratamento de aninhamento

### 19.3.2 Conjuntos FIRST e FOLLOW

Calcular e documentar conjuntos FIRST e FOLLOW para cada não-terminal. Inclua na documentação.

### 19.3.3 Tabela de Análise (Parsing Table)

Construir tabela LL(1) baseada nos conjuntos FIRST/FOLLOW, mapeando pares (não-terminal, terminal) para produção.

### 19.3.4 Parser Descendente Recursivo

Implementação inclui:

- Buffer de entrada para tokens
- Pilha de análise para parsing
- Funções recursivas para cada não-terminal
- Geração da árvore sintática durante o parsing

### 19.3.5 Funções de Teste

Funções de teste para validar:

- Expressões válidas simples/aninhadas
- Estruturas de controle válidas
- Entradas inválidas (erros sintáticos)
- Casos extremos (aninhamento profundo, expressões vazias)

## 19.4 Arquivos de Teste

Mínimo de **3** arquivos de texto, cada um com **10 linhas**.

Requisitos dos arquivos:

- Todas operações: `+`, `-`, `*`, `|`, `/`, `%`, `^`
- Comandos especiais: `(N RES)`, `(V MEM)`, `(MEM)`
- Pelo menos um laço de repetição
- Pelo menos uma tomada de decisão
- Literais inteiros, reais e uso de memórias
- Casos de erro sintático para validação

Arquivos devem estar no diretório do código e ser processados via argumento de linha de comando, e.g.:
`./AnalisadorSintatico teste1.txt`

## 19.5 Hospedagem no GitHub

O projeto deve ser hospedado em um repositório público exclusivo para o projeto. Criado por um aluno do grupo.

Conteúdo do repositório:

- Código-fonte (Python/C/C++)
- Arquivos de teste (mínimo 3)
- Funções de teste do analisador sintático
- Documentação completa (README.md)
- Arquivo markdown com gramática, conjuntos FIRST/FOLLOW, tabela LL(1) e árvore sintática da última execução

Organização:

- Commits claros
- Pull requests registrando contribuições
- Nome do repositório: nome do grupo no Canvas (e.g. `RA2_1`)
- Cada aluno deve documentar suas contribuições
- Não alterar usuário GitHub durante o projeto
- Não tornar repositório privado
- Uso de _issues_ recomendado

## 19.6 Requisitos do Código

As primeiras linhas devem conter:

```
// Integrantes do grupo (ordem alfabética):
// Nome Completo 1 - username1
// Nome Completo 2 - username2
// Nome Completo 3 - username3
// Nome Completo 4 - username4
//
// Nome do grupo no Canvas: [Nome do Grupo]
```

- Receber nome do arquivo de teste como argumento
- Código em Python/C/C++, funções nomeadas conforme Seção 7
- A árvore sintática além de estar na documentação deve ser salva em texto ou JSON

## 19.7 Divisão de Tarefas para a Fase 2

**Funções e responsabilidades sugeridas:**

- `lerTokens`: Leitura dos tokens da Fase 1 e definição das estruturas de controle
- `construirGramatica`: Definir gramática, calcular FIRST/FOLLOW, construir tabela LL(1)
- `parsear`: Análise sintática guiada pela tabela LL(1)
- `gerarArvore`: Construção e visualização da árvore sintática, main, integração

Árvore sintática também deve ser salva em arquivo (JSON ou texto).

### Resumo das interfaces e tarefas:

- Todos devem concordar sobre assinaturas e formatos de dados
- Testar isoladamente antes de integrar
- Utilizar main do Aluno 4 para integração final

## 19.8 Considerações para Integração

- Concordar sobre formato dos tokens e árvore sintática
- Testar cada módulo isoladamente
- Integração via main(), inserindo cada função de cada aluno conforme especificação
- Depuração com os 3 arquivos de teste

## 19.9 Avaliação

Critérios de avaliação:

- Funcionalidades do Analisador (70%)
  - Falhas na identificação de operações: -10% cada
  - Falhas nos laços: -20%
  - Falhas na tomada de decisão: -20%
  - Analisador só processa inteiros: -50%
  - Falha na árvore sintática: -30%
  - Gramática não-LL(1) ou conflitos: -20%
- Organização e Legibilidade do Código (15%)
  - Código claro, comentado e estruturado
  - README completo
  - Commits claros, repositório organizado
- Robustez (15%)
  - Tratamento de erros e mensagens claras
  - Testes diversos (válidos/inválidos)
  - Recuperação de erros

Trabalhos identificados como cópias terão nota zerada.

## 19.10 Prova de Autoria

- Um aluno do grupo sorteado por aplicativo online
- Após explicar o projeto, aluno sorteado escolhe número de 1 a 10 para uma pergunta
- Falha reduz 35% da nota automática do grupo

Todos devem entender o funcionamento completo do projeto.

## 19.11 Entrega

O repositório no GitHub deve conter:

- Código-fonte (Python/C/C++)
- Três arquivos de teste com dez linhas ou mais, válidos e inválidos, com estruturas de controle
- README.md detalhado
- Arquivo markdown com regras da gramática, FIRST/FOLLOW, tabela LL(1) e árvore sintática de um teste

Execução:

```
./AnalisadorSintatico teste1.txt
```

---

_Se precisar que eu gere o arquivo markdown pronto para download, basta pedir!_
<span style="display:none">[^1]</span>

<div align="center">⁂</div>

[^1]: Linguagens-Formais-e-Automatos-19-Fase-2-Analisador-Sintatico-\_-LL-1.html
