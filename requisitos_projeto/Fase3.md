# Linguagens Formais e Autômatos — Fase 3: Analisador Semântico

Este trabalho pode ser realizado em grupos de até **4** alunos. Grupos com mais de 4 membros terão o trabalho anulado. Leia todo este documento antes de começar e siga o seguinte código de ética: você pode discutir as questões com colegas, professores e amigos, consultar livros da disciplina, bibliotecas virtuais ou físicas, e a Internet em geral, em qualquer idioma, com ou sem uso de Inteligência Artificial. Contudo, o trabalho é seu e deve ser realizado por você. **Plágio resultará na anulação do trabalho**.

Os trabalhos entregues serão avaliados por uma ferramenta de Inteligência Artificial, que verificará a originalidade do texto e a autoria do código e o cumprimento de todas as regras de entrega e desenvolvimento. O trabalho deve ser entregue em um repositório público no GitHub. O resultado desta avaliação automatizada será a nota base do trabalho, que poderá ser alterada segundo prova de autoria.

É um projeto “Melhorado com o uso de Ferramentas de Inteligência Artificial”. O uso dessas ferramentas é incentivado para tarefas específicas, segundo o princípio fundamental: **Você é o arquiteto e o engenheiro; a IA é sua assistente. Você mantém total responsabilidade pelo código enviado**.

Permitido com IA:

- Gerar código repetitivo (_boilerplate_) e arquivos de configuração
- Explicar conceitos complexos e documentar
- Depurar erros e sugerir correções
- Escrever testes unitários e documentação
- Otimizar/refatorar código existente
- Fazer _brainstorming_ de ideias/arquitetura

Proibido:

- **Envio às Cegas**: enviar código gerado por IA sem revisão, compreensão ou modificação;
- **Contornar o Aprendizado**: IA não pode construir componentes centrais do projeto;
- **Violação de Licenças**: proibido enviar código que viole política acadêmica ou restrições legais.

## 20.1 Objetivo

Pesquisar e praticar os conceitos de analisadores léxico, sintático e semântico, desenvolvendo um programa em Python, C, ou **C++**. Este analisador semântico complementa o material de aula, aprimorando sua formação acadêmica por meio da construção de um analisador sobre um _parser_ LL(1), para a linguagem simplificada descrita neste documento, usando como entrada a árvore sintática abstrata gerada na Fase 2.

## 20.2 Descrição do Trabalho

- Ler um arquivo de texto contendo o código-fonte (uma declaração por linha, ASCII).
- Utilizar a árvore sintática abstrata gerada pelo sintático da Fase 2.
- Criar a **Gramática de Atributos** da linguagem.
- Implementar o analisador semântico para gerar a árvore sintática abstrata atribuída.
- Gerar relatório de análise semântica para julgamento de tipos e outras verificações.
- Detectar e reportar erros léxicos, sintáticos e semânticos com clareza.

**Importante:** Os três analisadores (léxico, sintático e semântico) serão utilizados em conjunto. Use o mesmo formato de tokens da Fase 1 e a mesma gramática da Fase 2.

Nesta fase, não é necessário gerar código Assembly.

### 20.2.1 Características da Linguagem

Declarações continuam com notação polonesa reversa (RPN): `(A B op)` onde `A` e `B` são operandos (números reais/inteiros ou memórias) e `op` é operador aritmético, _keyword_ ou identificador.

**Operadores suportados:**

- Adição: `+` (ex.: `(A B +)`)
- Subtração: `-` (ex.: `(A B -)`)
- Multiplicação: `*` (ex.: `(A B *)`)
- Divisão Real: `|` (ex.: `(A B |)`)
- Divisão Inteira: `/` (ex.: `(A B /)`)
- Resto: `%` (ex.: `(A B %)`)
- Potenciação: `^` (ex.: `(A B ^)`, expoente inteiro positivo)

**Precisão Numérica:**

- 8 bits: meia precisão (16 bits, IEEE 754)
- 16 bits: precisão simples (32 bits, IEEE 754)
- 32 bits: precisão dupla (64 bits, IEEE 754)
- 64 bits: precisão quádrupla (128 bits, IEEE 754)

As operações de divisão inteira e resto são exclusivas para inteiros.

**Expressões Aninhadas:** Sem limite definido.

- `(A (C D *) +)` soma `A` com `C * D`
- `((A B %) (D E *) /)` divide o resto de `A` por `B` pelo produto de `D` e `E`
- `((A B +) (C D *) |)` divide (divisão real) a soma de `A` e `B` pelo produto de `C` e `D`

**Tipos de Dados:**

- `int`: números inteiros
- `real` ou `float`: ponto flutuante
- `booleano`: resultado de operações relacionais (apenas temporário; não pode ser armazenado em memória)

**Operadores Relacionais:** (retornam booleano)

- `>` : maior que
- `<` : menor que
- `>=` : maior ou igual
- `<=` : menor ou igual
- `==` : igual
- `!=` : diferente

Todos aceitam operandos `int` ou `real` e retornam `booleano`.

### 20.2.2 Comandos Especiais

Mesmos da fase anterior:

- `(N RES)`: retorna resultado da expressão N linhas anteriores (`N` inteiro não-negativo)
- `(V MEM)`: armazena valor real `V` numa memória `MEM`
- `(MEM)`: retorna valor armazenado em `MEM` (se não inicializada: erro semântico)

Regra de escopo: cada arquivo = escopo independente. `MEM` pode ser qualquer conjunto de letras maiúsculas (ex: `MEM`, `VAR`, `X`, etc). `RES` é uma keyword.

### 20.2.3 Tomada de Decisão e Laços

A gramática agora deve incluir estruturas de decisão e laços de repetição (definidas em notação pós-fixada/RPN), conforme Fase 2.

## 20.3 Analisador Semântico

Crie a árvore sintática abstrata atribuída aplicando as regras da Gramática de Atributos.

**Verificações:**

- Julgamento de tipos (compatibilidade)
- Verificação de memória (inicializada ou não)
- Validação de comandos especiais
- Verificação de estruturas de controle (decisão e laços)
- Detecção e reporte de erros semânticos com linha e causa
- Geração de relatório detalhado das verificações e estrutura da árvore

### 20.3.1 Gramática de Atributos

Defina regras para operações, comandos especiais e estruturas de controle. Cada produção deve ter atributos: tipo, valor, inicialização, escopo.

**Atributos:**

- Sintetizados (recebem valores dos filhos)
- Herdados (recebem valores do pai ou irmãos)

**Principais atributos:**

- `tipo`: tipo da expressão (int, real, booleano)
- `valor`: valor calculado quando aplicável
- `inicializada`: para memórias
- `escopo`: escopo de variável

**Exemplo de regras:**

#### Adição de Inteiros

$$
\frac{\Gamma \vdash e_1 : \text{int} \quad \Gamma \vdash e_2 : \text{int}}{\Gamma \vdash e_1 + e_2 : \text{int}}
$$

#### Adição com promoção de tipo

$$
\frac{\Gamma \vdash e_1 : \text{int} \quad \Gamma \vdash e_2 : \text{float}}{\Gamma \vdash e_1 + e_2 : \text{float}}
$$

ou

$$
\frac{\Gamma \vdash e_1 : T_1 \quad \Gamma \vdash e_2 : T_2}{\Gamma \vdash e_1 + e_2 : \text{promover\_tipo}(T_1, T_2)}
$$

#### Estrutura condicional

$$
\frac{\Gamma \vdash e_1 : \text{booleano} \quad \Gamma \vdash e_2 : T \quad \Gamma \vdash e_3 : T}{\Gamma \vdash \text{if } e_1 \text{ then } e_2 \text{ else } e_3 : T}
$$

#### Declaração de variável

$$
\frac{\Gamma \vdash e : T' \quad T' \leq T \quad \Gamma[x \mapsto T] \vdash e_{corpo} : T_{corpo}}{\Gamma \vdash (x : T \leftarrow e; e_{corpo}) : T_{corpo}}
$$

#### Chamada de função

$$
\frac{\text{tabela}(f) = (T_1, \ldots, T_n) \rightarrow T_{ret} \quad \Gamma \vdash e_i : T_i' \quad T_i' \leq T_i \text{ para } i=1..n}{\Gamma \vdash f(e_1, \ldots, e_n) : T_{ret}}
$$

**Adaptação para RPN**: Sintaxe muda para RPN, mas semântica é igual.

**Exemplo de aplicação em RPN**

Para `(5 3 +)`:

- `Γ ⊢ 5 : int`
- `Γ ⊢ 3 : int`
- Pela regra: `Γ ⊢ 5 + 3 : int`

Para `(5.0 3 +)`:

- `Γ ⊢ 5.0 : float`
- `Γ ⊢ 3 : int`
- `Γ ⊢ 5.0 + 3 : float`

## 20.4 Arquivos de Teste

Mínimo de **3 arquivos texto** com pelo menos 10 linhas cada, cobrindo:

- Todas operações
- Comandos especiais
- Um laço de repetição
- Uma tomada de decisão
- Literais inteiros/reais, memórias
- Casos com erros semânticos

Os arquivos devem estar junto ao código-fonte e serem processados por linha de comando (ex.: `./compilar teste1.txt`).

**Inclua no README as rotinas de teste utilizadas, mesmo sem sistema de testes automatizados.**

## 20.5 Hospedagem no GitHub

Repositório público e exclusivo para o projeto.

Conteúdo:

- Código-fonte (Python, C ou **C++**)
- Arquivos de teste (mínimo 3)
- Documentação: README.md com nome da instituição, ano, disciplina, professor, integrantes (ordem alfabética), instruções, exemplos
- Arquivo markdown com gramática de atributos
- Arquivo markdown com árvore sintática da última execução
- Arquivo markdown com erros semânticos detectados
- Arquivo markdown com o julgamento de tipos mostrando regras aplicadas

Organização:

- Commits claros
- Pull requests dos alunos
- Repositório nomeado pelo grupo
- Cada aluno deve documentar contribuições
- Não tornar o repositório privado
- _Issues_ recomendadas

## 20.6 Requisitos do Código

Primeiras linhas do código:

```c
// Integrantes do grupo (ordem alfabética):
// Nome Completo 1 - username1
// Nome Completo 2 - username2
// Nome Completo 3 - username3
// Nome Completo 4 - username4
//
// Nome do grupo no Canvas: [Nome do Grupo]
```

Em Python, use `#` para comentários.

O programa deve receber o nome do arquivo de teste por argumento e rodar léxico, sintático e semântico em sequência, gravando árvore sintática abstrata atribuída e os arquivos em markdown. Os erros semânticos (se houver) devem aparecer no console.

Funções devem estar nomeadas conforme especificado nas próximas seções.

## 20.7 Divisão de Tarefas para a Fase 3

Até quatro alunos, tarefas:

- **Aluno 1**: `definirGramaticaAtributos` e regras semânticas
- **Aluno 2**: `analisarSemantica` e verificação de tipos
- **Aluno 3**: `analisarSemanticaMemoria` e `analisarSemanticaControle`
- **Aluno 4**: `gerarArvoreAtribuida` e integração

A árvore sintática atribuída deve ser salva também em JSON para interoperabilidade. Formato: tipo do vértice, tipo inferido, filhos, número da linha.

### 20.7.1 Aluno 1: Função `definirGramaticaAtributos` e regras semânticas

Responsabilidades:

- Implementar a função para especificar regras semânticas e definir atributos
- Documentar gramática de atributos completa em EBNF
- Criar Tabela de Símbolos

Tarefas:

- Regras de verificação de tipos para operadores aritméticos
- Regras para escopo/memória
- Ações semânticas para controle (decisão/laços)
- Funções auxiliares de tabela de símbolos

### 20.7.2 Aluno 2: Função `analisarSemantica` e verificação de tipos

Responsabilidades:

- Implementar função para percorrer árvore sintática e aplicar regras de tipo
- Detectar/reportar erros de tipo
- Coerção de tipo quando necessário

Mensagem de erro:

```
ERRO SEMÂNTICO [Linha X]: <descrição>
Contexto: <trecho relevante do código>
```

Tarefas:

- Percurso da árvore (ex: pós-ordem)
- Validar compatibilidade de tipos
- Verificar expoente da potenciação como inteiro
- Garantir operandos de `/` e `%` inteiros
- Funções de teste específicas

### 20.7.3 Aluno 3: Funções `analisarSemanticaMemoria` e `analisarSemanticaControle`

Responsabilidades:

- Validar uso de memórias e estruturas de controle
- Memórias inicializadas antes de serem lidas
- Uso correto dos comandos
- Condições de controle válidas

Interface:

- Entrada: árvore sintática, Tabela de Símbolos
- Saída: lista de erros semânticos e tabela atualizada

### 20.7.4 Aluno 4: Função `gerarArvoreAtribuida`, interface e integração

Responsabilidades:

- Construir árvore sintática atribuída final
- Integrar fases no `main()`
- Gerar relatórios em markdown
- Testar sistema completo

## 20.8 Considerações para Integração

- Concordar sobre formatos de dados (estruturas da árvore, Tabela de Símbolos)
- Testar módulos isolados antes da integração final
- Integração sequencial das funções das fases
- Testes completos dos arquivos de teste, validando detecção de erros

## 20.9 Avaliação

### Funcionalidades do Analisador (70%)

- Verificação de tipos correta: base
- Falha em memória: -20%
- Falha em controle: -20%
- Falha para tipo de expoente: -10%
- Falha na árvore sintática atribuída: -30%
- Gramática de atributos mal documentada: -20%

### Organização e Legibilidade (15%)

- Código claro, comentado e estruturado
- README completo
- Sintaxe bem documentada
- Commits claros e organização

### Robustez (15%)

- Tratamento de erros semânticos
- Testes cobrindo todos os casos
- Geração correta dos arquivos de saída

Trabalhos identificados como cópias terão nota zerada.

## 20.10 Prova de Autoria

- Aluno do grupo sorteado online responderá perguntas técnicas sobre qualquer parte do projeto.
- Falha implica em **redução de 35%** da nota para o grupo.

## 20.11 Entrega

### Código-fonte

- Programa completo em Python/C/C++
- Todas as funções implementadas

### Arquivos de teste

- Mínimo 3, cada um com ao menos 10 linhas
- Casos válidos e inválidos, incluindo estruturas de controle

### Documentação

- README.md detalhado com informação institucional, instrução de execução, sintaxe das estruturas, exemplos

### Arquivos de saída em markdown gerados:

- Gramática de atributos
- Relatório de julgamento de tipos
- Relatório de erros semânticos
- Representação da árvore sintática abstrata atribuída

### Formato de execução

```
./compilar teste1.txt
```

---

Se quiser o arquivo markdown pronto para download, é só pedir!
<span style="display:none">[^1]</span>

<div align="center">⁂</div>

[^1]: Linguagens-Formais-e-Automatos-20-Fase-3-Analisador-Semantico.html
