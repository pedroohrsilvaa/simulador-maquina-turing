from modelos import (
    criar_maquina_loop_infinito,
    criar_reconhecedor_anbncn,
    criar_transdutor_incremento_binario,
)


def exibir_definicao_formal(mt) -> None:
    """Mostra a 7-tupla formal M = (Q, Sigma, Gamma, delta, q0, B, F) no terminal."""
    print("\n" + "=" * 65)
    print(f"DEFINIÇÃO FORMAL: {mt.nome}")
    print("=" * 65)
    print(f"Q (Estados)           : {sorted(list(mt.Q))}")
    print(f"Sigma (Alf. Entrada)  : {sorted(list(mt.Sigma))}")
    print(f"Gamma (Alf. Fita)     : {sorted(list(mt.Gamma))}")
    print(f"q0 (Estado Inicial)   : {mt.q0}")
    print(f"B (Símbolo Branco)    : '{mt.B}'")
    print(f"F (Estados Finais)    : {sorted(list(mt.F))}")
    print("\nFunção de Transição delta(estado, lido) -> (novo_estado, escrito, direcao):")
    for (estado, lido), (novo_estado, escrito, direcao) in mt.delta.items():
        print(f"  delta({estado}, '{lido}') = ({novo_estado}, '{escrito}', {direcao})")
    print("=" * 65)


def escolher_modo_exibicao() -> tuple[str, float]:
    """Permite escolher entre animação em tempo real, passo a passo ou execução direta."""
    print("\nEscolha o modo de visualização:")
    print("  [1] Animado em tempo real (padrão - 0.35s por passo)")
    print("  [2] Passo a passo manual (pressionando Enter)")
    print("  [3] Direto (sem pausas)")
    opcao = input("Modo [1/2/3] (Enter = 1): ").strip()

    if opcao == "2":
        return "passo_a_passo", 0.0
    if opcao == "3":
        return "direto", 0.0
    return "animado", 0.35


def pedir_limite_passos(padrao: int) -> int:
    """Lê o limite máximo de iterações para demonstrar o Problema da Parada."""
    entrada = input(f"Limite máximo de passos (Enter = {padrao}): ").strip()
    if entrada.isdigit() and int(entrada) > 0:
        return int(entrada)
    return padrao


def menu_principal() -> None:
    while True:
        print("\n" + "#" * 65)
        print("   SIMULADOR DE MÁQUINA DE TURING - RECONHECEDOR E TRANSDUTOR")
        print("#" * 65)
        print("  [1] Reconhecedor : Linguagem L = { a^n b^n c^n | n >= 1 }")
        print("  [2] Transdutor   : Incrementador Binário (+1 na fita)")
        print("  [3] Problema da Parada : Demonstração de Loop Infinito")
        print("  [0] Sair")
        print("-" * 65)

        escolha = input("Selecione uma opção: ").strip()

        if escolha == "0":
            print("\nEncerrando o simulador. Boa apresentação!")
            break

        if escolha == "1":
            mt = criar_reconhecedor_anbncn()
            sugestao = "aabbcc"
            limite_padrao = 100
        elif escolha == "2":
            mt = criar_transdutor_incremento_binario()
            sugestao = "1011"
            limite_padrao = 100
        elif escolha == "3":
            mt = criar_maquina_loop_infinito()
            sugestao = "101"
            limite_padrao = 12
        else:
            print("\n[!] Opção inválida. Digite 1, 2, 3 ou 0.")
            continue

        # Exibe a teoria formal antes da execução
        ver_formal = input("\nExibir definição formal (7-tupla e tabela delta)? [S/n]: ").strip().lower()
        if ver_formal != "n":
            exibir_definicao_formal(mt)

        # Loop interno para testar várias palavras seguidas na mesma máquina
        while True:
            palavra = input(f"\nDigite a palavra de entrada w (Enter = '{sugestao}'): ").strip()
            if palavra == "":
                palavra = sugestao

            max_passos = pedir_limite_passos(limite_padrao)
            modo, atraso = escolher_modo_exibicao()

            mt.executar(
                palavra_entrada=palavra,
                max_passos=max_passos,
                modo_exibicao=modo,
                atraso=atraso,
            )

            repetir = input("Testar outra palavra nesta mesma máquina? [s/N]: ").strip().lower()
            if repetir != "s":
                break


if __name__ == "__main__":
    menu_principal()