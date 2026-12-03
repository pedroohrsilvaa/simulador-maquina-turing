from maquina_turing import MaquinaDeTuring


def criar_reconhecedor_anbncn() -> MaquinaDeTuring:
    """
    Reconhecedor para a linguagem sensível ao contexto:
    L = { a^n b^n c^n | n >= 1 }
    Estratégia: marca 'a'->'X', 'b'->'Y' e 'c'->'Z' em ciclos sucessivos.
    """
    transicoes = {
        # q0: Procura o próximo 'a' para iniciar um ciclo; se achar 'Y', vai conferir o fim
        ("q0", "a"): ("q1", "X", "R"),
        ("q0", "Y"): ("q4", "Y", "R"),

        # q1: Avança sobre 'a' e 'Y' até marcar o primeiro 'b' como 'Y'
        ("q1", "a"): ("q1", "a", "R"),
        ("q1", "Y"): ("q1", "Y", "R"),
        ("q1", "b"): ("q2", "Y", "R"),

        # q2: Avança sobre 'b' e 'Z' até marcar o primeiro 'c' como 'Z'
        ("q2", "b"): ("q2", "b", "R"),
        ("q2", "Z"): ("q2", "Z", "R"),
        ("q2", "c"): ("q3", "Z", "L"),

        # q3: Recua para a esquerda até reencontrar o último 'X' marcado
        ("q3", "a"): ("q3", "a", "L"),
        ("q3", "b"): ("q3", "b", "L"),
        ("q3", "Y"): ("q3", "Y", "L"),
        ("q3", "Z"): ("q3", "Z", "L"),
        ("q3", "X"): ("q0", "X", "R"),

        # q4 e q5: Conferem se restam apenas 'Y' seguidos de 'Z' até ao branco '_'
        ("q4", "Y"): ("q4", "Y", "R"),
        ("q4", "Z"): ("q5", "Z", "R"),
        ("q5", "Z"): ("q5", "Z", "R"),
        ("q5", "_"): ("qf", "_", "R"),
    }

    return MaquinaDeTuring(
        nome="Reconhecedor L = {a^n b^n c^n | n >= 1}",
        estados={"q0", "q1", "q2", "q3", "q4", "q5", "qf"},
        alfabeto_entrada={"a", "b", "c"},
        alfabeto_fita={"a", "b", "c", "X", "Y", "Z", "_"},
        transicoes=transicoes,
        estado_inicial="q0",
        estados_finais={"qf"},
    )


def criar_transdutor_incremento_binario() -> MaquinaDeTuring:
    """
    Transdutor que soma +1 a um número binário escrito na fita.
    Exemplo: '1011' -> '1100' | '111' -> '1000' (expande para a esquerda).
    """
    transicoes = {
        # q0: Caminha até ao final do número binário à direita
        ("q0", "0"): ("q0", "0", "R"),
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "_"): ("q1", "_", "L"),

        # q1: Soma +1 da direita para a esquerda propagando o transporte ('vai um')
        ("q1", "1"): ("q1", "0", "L"),
        ("q1", "0"): ("qf", "1", "L"),
        ("q1", "_"): ("qf", "1", "L"),
    }

    return MaquinaDeTuring(
        nome="Transdutor: Incrementador Binário (+1)",
        estados={"q0", "q1", "qf"},
        alfabeto_entrada={"0", "1"},
        alfabeto_fita={"0", "1", "_"},
        transicoes=transicoes,
        estado_inicial="q0",
        estados_finais={"qf"},
    )


def criar_maquina_loop_infinito() -> MaquinaDeTuring:
    """
    Máquina sem condição de parada para demonstrar o Problema da Parada
    e o funcionamento do limite configurável de passos.
    """
    transicoes = {
        ("q0", "0"): ("q0", "0", "R"),
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "_"): ("q0", "_", "R"),
    }

    return MaquinaDeTuring(
        nome="Demonstração: Loop Infinito (Problema da Parada)",
        estados={"q0", "qf"},
        alfabeto_entrada={"0", "1"},
        alfabeto_fita={"0", "1", "_"},
        transicoes=transicoes,
        estado_inicial="q0",
        estados_finais={"qf"},
    )


# Bloco de validação rápida dos 3 modelos
if __name__ == "__main__":
    rec = criar_reconhecedor_anbncn()
    rec.executar("aabbcc", max_passos=100, modo_exibicao="direto")
    rec.executar("aabbc", max_passos=100, modo_exibicao="direto")

    trans = criar_transdutor_incremento_binario()
    trans.executar("111", max_passos=50, modo_exibicao="direto")

    loop = criar_maquina_loop_infinito()
    loop.executar("10", max_passos=10, modo_exibicao="direto")