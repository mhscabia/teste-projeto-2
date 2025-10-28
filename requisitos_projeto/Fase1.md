# Projeto Prático — Fase 1

Este trabalho pode ser realizado em grupos de até $4$ alunos.

**Grupos com mais de 4 membros terão o trabalho anulado**. Leia todo este texto antes de começar e siga o seguinte código de ética: *você pode discutir as questões com colegas, professores e amigos, consultar livros da disciplina, bibliotecas virtuais ou físicas, e a Internet em geral, em qualquer idioma. Você pode usar qualquer ferramenta de Inteligência Artificial para dúvidas, mas não para fazer o trabalho no seu lugar. O trabalho é seu e deve ser realizado por você. Plágio resultará na anulação do trabalho*.

Os trabalhos entregues serão avaliados por uma ferramenta de Inteligência Artificial, que verificará a originalidade do texto e a autoria do código. O trabalho deve ser entregue em um repositório público no **GitHub**.

## 18.1 Objetivo

Pesquisar e praticar conceitos de analisador léxico para desenvolver um programa em **Python**, **C** ou **C++** que processe expressões aritméticas em notação polonesa reversa (RPN), conforme definida neste texto, a partir de um arquivo de texto, utilizando **máquinas de estado finito** (FSMs) implementadas obrigatoriamente com funções. O programa deve executar as expressões em um ambiente de teste (ex.: o notebook do aluno) e em um Arduino Uno ou Mega. O seu trabalho será gerar o código Assembly, compatível com a arquitetura do Arduino Uno ou Mega. Um guia de como compilar e executar o código Assembly está incluído na seção Chapter 19 no final deste documento.

## 18.2 Descrição do Trabalho

O objetivo é desenvolver um programa capaz de:

- Ler um arquivo de texto contendo expressões aritméticas em **Escritas RPN**, segundo o formato especificado neste documento, com uma expressão por linha. Este arquivo contém o código do programa que será analisado pelo analisador léxico.
- Analisar as expressões usando um analisador léxico baseado em Autômatos Finitos Determinísticos, com estados implementados por funções.
- Transformar as expressões em um texto contendo o código Assembly para o Arduino (uno|mega), utilizando as operações aritméticas e comandos especiais especificados. As operações serão realizadas no Arduino.
- Executar as expressões em um Arduino (Uno|Mega), de forma que os resultados possam ser acompanhados (display, leds ou serial).
- Hospedar o código, arquivos de teste e documentação em um repositório público no **GitHub**.


### 18.2.1 Características Especiais

As expressões devem ser escritas em notação RPN, no formato `(A B op)`, no qual `A` e `B` são números reais, os operandos, e `op` é um operador aritmético entre os listados neste documento. O programa deve suportar operações aritméticas básicas listadas neste documento, comandos especiais para manipulação de memória, e deve ser capaz de lidar com expressões aninhadas sem limites de aninhamento.

**Operadores suportados na Fase 1:**

- Adição: `+` (ex.: `(A B +)`);
- Subtração: `-` (ex.: `(A B -)`);
- Multiplicação: `*` (ex.: `(A B *)`);
- Divisão real: `/` (ex.: `(A B /)`);
- Divisão inteira: `/` (para inteiros);
- Resto da divisão inteira: `%` (ex.: `(A B %)`);
- Potenciação: `^` (ex.: `(A B ^)`, onde `B` é um inteiro positivo);

Todas as operações (exceto divisão inteira e resto) usam números reais em formato de meia precisão (16 bits, IEEE 754), com duas casas decimais.

Expressões podem ser aninhadas sem limite, por exemplo:

- `(A (C D *) +)`: Soma `A` ao produto de `C` e `D`;
- `((A B *) (D E *) /)`: Divide o produto de `A` e `B` pelo produto de `D` e `E`;
- `((A B +) (C D *) /)`: Divide a soma de `A` e `B` pelo produto de `C` e `D`.

A ordem de precedência das operações segue a ordem usual em matemática.

### 18.2.2 Comandos Especiais

A linguagem inclui comandos especiais para manipulação de memória e resultados:

- `(N RES)`: Retorna o resultado da expressão `N` linhas anteriores (`N` é um inteiro não negativo).
- `(V MEM)`: Armazena o valor real `V` em uma memória chamada `MEM`.
- `(MEM)`: Retorna o valor armazenado em `MEM`. Se a memória não foi inicializada, retorna $0.0$.

Cada arquivo de texto representa um escopo independente de memória.

- `MEM` pode ser qualquer conjunto de letras maiúsculas, como `MEM`, `VAR`, `X`, etc.
- `RES` é a única *keyword* da linguagem nesta fase.


## 18.3 Analisador Léxico com Autômatos Finitos Determinístico

O analisador léxico deve ser implementado usando **Autômatos Finitos Determinísticos**, com **cada estado representado por uma função**. Qualquer forma diferente de implementação provocará o zeramento do trabalho.

O Autômato Finito Determinístico deve reconhecer *tokens* válidos: números reais (duas casas decimais), operadores (`+`, `-`, `*`, `/`, `%`, `^`), comandos especiais (`RES`, `MEM`), e parênteses.

### Funções de teste devem cobrir:

- Entradas válidas (ex.: `(3.14 2.0 +)`, `(5 RES)`, `(10.5 CONTADOr)`);
- Entradas inválidas (ex.: `(3.14 2.0 &)`, `3.14.5`, `3,45` ou parênteses desbalanceados).


## 18.4 Arquivos de Teste

- Fornecer **mínimo de 3 arquivos de texto**, cada um com **pelo menos 10 linhas** de expressões conforme este documento.
- Cada arquivo deve incluir todas as operações (`+`, `-`, `*`, `/`, `%`, `^`) e comandos especiais (`(N RES)`, `(V MEM)`, `(MEM)`).
- Os arquivos devem estar no mesmo diretório do código-fonte e ser processados via argumento de linha de comando (ex.: `./NomeDoSeuPrograma teste1.txt`).
- O programa não deve incluir menu ou qualquer seleção interativa de arquivos.


## 18.5 Hospedagem no GitHub

O projeto deve ser hospedado em um repositório público no **GitHub**. Se o professor não indicar qual repositório deve ser usado, o repositório deve ser criado por um dos alunos do grupo.

O repositório deve conter:

- Código-fonte do programa;
- Arquivos de teste (mínimo 3);
- Funções de teste para o analisador léxico;
- Última versão do Código Assembly para Arduino gerado pelo programa;
- Documentação (ex.: README.md) explicando como compilar, executar e testar o programa, com nome da instituição, disciplina, professor e nomes dos alunos do grupo (em ordem alfabética seguido do usuário no GitHub).

O repositório deve ser organizado com *commits* claros, e contribuições registradas em *pull requests*.

## 18.6 Requisitos do Código

- As primeiras linhas do código devem conter:
    - Nomes dos integrantes do grupo, em ordem alfabética, seguidos do usuário no GitHub;
    - Nome do grupo no ambiente virtual de aprendizagem (Canvas).
- O programa deve receber o nome do arquivo de teste como argumento na linha de comando.
- O código deve ser escrito em **Python**, **C** ou **C++**, com funções nomeadas conforme a Section 18.7.
- A última versão do código Assembly deve ser funcional e incluída no repositório.
- A versão em Assembly deve refletir exatamente o algoritmo explicitado em cada texto de teste.


## 18.7 Divisão de Tarefas para a Fase 1

Tarefas sugeridas para grupos de até quatro alunos:

### Aluno 1: `parseExpressao` e Analisador Léxico

- Função: `parseExpressao(linha, tokens)` para analisar linhas e extrair tokens usando um AFD, com validação de tokens, detecção de erros e funções de teste.
- Interface: recebe linha de texto e retorna vetor de tokens.


### Aluno 2: `executarExpressao` e Gerenciamento de Memória

- Função: `executarExpressao(tokens, resultados, memoria)` para executar expressões RPN e comandos, manutenção de memória, histórico de resultados e funções de teste.
- Interface: recebe tokens e atualiza resultados/memória.


### Aluno 3: `gerarAssembly` e Leitura de Arquivo

- Função: `gerarAssembly(tokens, codigoAssembly)` para gerar código para Arduino, além de função para ler arquivos de entrada.
- Interface: leitura de arquivo fornece linhas para o parser; `gerarAssembly` produz código.


### Aluno 4: `exibirResultados`, Interface de Usuário e Testes

- Função: `exibirResultados(resultados)` para exibição dos resultados, interface/menu, e funções de teste para o conjunto do programa.
- Interface: usa resultados para exibir saídas, gerencia execução do programa.

**Nota:** O vetor de *tokens* gerado deve ser salvo em txt para uso nas próximas fases.

## 18.8 Considerações para Integração

- Concordar sobre assinaturas/funções e formatos de dados.
- Testar cada parte isoladamente.
- Passos: integrar funções, resolver conflitos em grupo e executar testes finais.


## 18.9 Avaliação

- **Cálculos e Funcionalidades (70%)**: implementação completa das operações, comandos especiais, analisador léxico com AFD. Uso de expressões regulares reduz drasticamente a nota.
- **Organização e Legibilidade do Código (15%)**
- **Robustez (15%)**


## 18.10 Prova de Autoria

- Um aluno será sorteado para responder perguntas de uma lista de 10; falha reduz nota em 35%.


## 18.11 Entrega

O repositório deve conter:

- Código-fonte (Python/C/C++);
- Três arquivos de teste;
- Funções de teste para o léxico;
- Código Assembly;
- Arquivo txt contendo tokens da última execução;
- README de instruções;
- Compilação/executável via `./NomeDoSeuPrograma.cpp`.


# 19 Guia de Compilação e Execução do Código Assembly

## 19.1 Toolchain Assembly para Arduino

O toolchain padrão para AVR (Arduino Uno/Mega) é **AVR-GCC Toolchain** e **AVRDUDE**. O guia mostra como compilar e enviar Assembly (`.s`) para a placa sem a IDE.

### Instalação — Linux (Debian/Ubuntu)

```bash
sudo apt update
sudo apt install gcc-avr binutils-avr avr-libc avrdude
```


### Instalação — Windows

- Baixe o “AVR 8-bit Toolchain” no site da Microchip.
- Instale o programa e adicione a pasta `bin` ao PATH.
- Instale `avrdude` via Chocolatey/Scoop: `choco install avrdude`.
- Alternativamente, utilize o WSL.


### Processo (Exemplo Arduino UNO)

```bash
# Variáveis principais
FILENAME=meu_codigo
MCU=atmega328p
AVRDUDE_PARTNO=m328p
AVRDUDE_PROGRAMMER=arduino
AVRDUDE_PORT=COM3 # Ou /dev/ttyACM0
AVRDUDE_BAUDRATE=115200

# 1. Montar/Linkar
avr-gcc -mmcu=$MCU -o $FILENAME.elf $FILENAME.s
# 2. ELF para HEX
avr-objcopy -O ihex -R .eeprom $FILENAME.elf $FILENAME.hex
# 3. Upload
avrdude -c $AVRDUDE_PROGRAMMER -p $AVRDUDE_PARTNO -P $AVRDUDE_PORT -b $AVRDUDE_BAUDRATE -U flash:w:$FILENAME.hex
```


### Para Arduino MEGA

Altere para:

```
MCU=atmega2560
AVRDUDE_PARTNO=m2560
AVRDUDE_PROGRAMMER=wiring
AVRDUDE_PORT=COM4
```

**Observações:**

- `avr-gcc` usa `-mmcu=atmega328p`, `avrdude` usa `-p m328p`.
- Se necessário, pressione reset na placa antes do upload.

***

*Se preferir, posso entregar o arquivo como texto pronto para download.*
<span style="display:none">[^1]</span>

<div align="center">⁂</div>

[^1]: Linguagens-Formais-e-Automatos-18-Fase-1-Projeto-Pratico.html

