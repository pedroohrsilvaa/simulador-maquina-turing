# Simulador de Máquina de Turing (Reconhecedor e Transdutor)

Projeto desenvolvido para a 2ª Avaliação (AV2) da disciplina de **Linguagens Formais e Autômatos** (6º Período de Ciência da Computação — UNINASSAU Paulista).

## Apresentação (Prezi)
* **Link dos slides:** [Acessar apresentação no Prezi](https://prezi.com/page/wvtjf38HofKwmfQNkEvhkn/simulador-de-m%C3%A1quina-de-turing-reconhecedor-e-transdutor?referral_token=h85QvElnB3FN)

## Fundamentação Formal

O simulador implementa uma Máquina de Turing Determinística definida pela 7-tupla:

$$M = (Q, \Sigma, \Gamma, \delta, q_0, B, F)$$

* **$Q$**: Conjunto finito de estados internos.
* **$\Sigma$**: Alfabeto de entrada.
* **$\Gamma$**: Alfabeto da fita ($\Sigma \subset \Gamma$ e $B \in \Gamma$).
* **$\delta$**: Função de transição parcial $\delta: Q \times \Gamma \rightarrow Q \times \Gamma \times \{L, R\}$.
* **$q_0$**: Estado inicial ($q_0 \in Q$).
* **$B$**: Símbolo branco padrão (`_`), que preenche a fita infinita nas posições não utilizadas.
* **$F$**: Conjunto de estados de aceitação ($F \subseteq Q$).

## Arquitetura do Projeto

O código foi modularizado em Python 3.x utilizando apenas bibliotecas padrão (`time`):

* `fita.py`: Implementa a classe `Fita` usando dicionário indexado por inteiros (`{posição: símbolo}`), permitindo expansão infinita tanto para a direita quanto para índices negativos à esquerda em tempo $O(1)$.
* `maquina_turing.py`: Implementa o motor `MaquinaDeTuring`, responsável por aplicar $\delta$, atualizar o cabeçote (`L`/`R`), exibir as configurações instantâneas e interromper a execução ao atingir o limite configurável de passos (demonstração do **Problema da Parada**).
* `modelos.py`: Contém as definições formais pré-configuradas para:
  1. **Reconhecedor:** Linguagem sensível ao contexto $L = \{a^n b^n c^n \mid n \ge 1\}$.
  2. **Transdutor:** Incrementador binário ($+1$ escrito diretamente na fita).
  3. **Problema da Parada:** Máquina em loop infinito para teste de limite de iterações.
* `main.py`: Interface interativa via terminal (CLI) com modos de exibição animado, passo a passo manual e execução direta.

## Como Executar

1. Certifique-se de ter o **Python 3.10+** instalado.
2. No terminal, navegue até a pasta do projeto e execute:

```bash
python main.py
```

## Declaração de Uso de Inteligência Artificial

Registro de Uso de Inteligência Artificial
Em conformidade com as orientações da disciplina, registra-se que a ferramenta de Inteligência Artificial Google Gemini foi utilizada como suporte de estudo na revisão da formalização matemática da 7-tupla, na estruturação modular das classes em Python e na organização da documentação deste projeto.
