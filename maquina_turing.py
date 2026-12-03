import time
from fita import Fita


class MaquinaDeTuring:
    """
    Implementação formal de uma Máquina de Turing Determinística.
    Definição: M = (Q, Sigma, Gamma, delta, q0, B, F)
    """

    def __init__(
        self,
        nome: str,
        estados: set,
        alfabeto_entrada: set,
        alfabeto_fita: set,
        transicoes: dict,
        estado_inicial: str,
        estados_finais: set,
        simbolo_branco: str = "_",
    ):
        self.nome = nome
        self.Q = estados
        self.Sigma = alfabeto_entrada
        self.Gamma = alfabeto_fita
        self.delta = transicoes  # {(estado, lido): (novo_estado, escrito, direcao)}
        self.q0 = estado_inicial
        self.F = estados_finais
        self.B = simbolo_branco

    def executar(
        self,
        palavra_entrada: str,
        max_passos: int = 100,
        modo_exibicao: str = "animado",
        atraso: float = 0.4,
    ) -> dict:
        """
        Executa a máquina sobre uma palavra de entrada.
        modo_exibicao:
          - 'animado': avança sozinho com pausa de 'atraso' segundos
          - 'passo_a_passo': espera o usuário apertar Enter a cada transição
          - 'direto': executa sem pausas (ideal para testes rápidos)
        """
        fita = Fita(palavra_entrada, self.B)
        estado_atual = self.q0
        cabecote = 0
        passos = 0

        print(f"\n=== INICIANDO: {self.nome} ===")
        print(f"Entrada: '{palavra_entrada}' | Estado inicial: {estado_atual} | Limite: {max_passos} passos\n")
        print(f"Passo 0 [Estado: {estado_atual}] (Configuração Inicial)")
        print(fita.desenhar(cabecote))
        print("-" * 65)

        while passos < max_passos:
            # 1. Verifica se atingiu um estado de aceitação (F)
            if estado_atual in self.F:
                return self._resultado("ACEITA", fita, estado_atual, passos)

            simbolo_lido = fita.ler(cabecote)
            chave_transicao = (estado_atual, simbolo_lido)

            # 2. Verifica se existe transição definida em delta(q, X)
            if chave_transicao not in self.delta:
                return self._resultado("REJEITADA", fita, estado_atual, passos)

            # 3. Aplica a transição: delta(q, X) = (p, Y, D)
            novo_estado, simbolo_escrito, direcao = self.delta[chave_transicao]

            fita.escrever(cabecote, simbolo_escrito)
            estado_atual = novo_estado

            if direcao == "R":
                cabecote += 1
            elif direcao == "L":
                cabecote -= 1

            passos += 1

            # Exibe a configuração instantânea atual no terminal
            if modo_exibicao == "animado":
                time.sleep(atraso)
            elif modo_exibicao == "passo_a_passo":
                input("Pressione [Enter] para o próximo passo...")

            print(
                f"Passo {passos} | Leu '{simbolo_lido}' -> Escreveu '{simbolo_escrito}', "
                f"Moveu '{direcao}' | Novo Estado: {estado_atual}"
            )
            print(fita.desenhar(cabecote))
            print("-" * 65)

        # Checagem final caso tenha aceitado exatamente no último passo permitido
        if estado_atual in self.F:
            return self._resultado("ACEITA", fita, estado_atual, passos)

        # 4. Se saiu do loop por atingir max_passos, alerta sobre o Problema da Parada
        return self._resultado("LIMITE_ATINGIDO (Possível Loop Infinito)", fita, estado_atual, passos)

    def _resultado(self, status: str, fita: Fita, estado_final: str, passos: int) -> dict:
        saida_fita = fita.conteudo_final()
        print(f"\n>>> RESULTADO: {status}")
        print(f">>> Estado de parada: {estado_final} | Total de passos: {passos}")
        print(f">>> Conteúdo final da fita (Saída Transdutor): '{saida_fita}'\n")
        return {
            "status": status,
            "estado_final": estado_final,
            "passos": passos,
            "saida_fita": saida_fita,
        }


# Teste rápido do motor com uma máquina simples que troca '0' por '1' e '1' por '0'
if __name__ == "__main__":
    mt_teste = MaquinaDeTuring(
        nome="Teste Inversor de Bits",
        estados={"q0", "qf"},
        alfabeto_entrada={"0", "1"},
        alfabeto_fita={"0", "1", "_"},
        transicoes={
            ("q0", "0"): ("q0", "1", "R"),
            ("q0", "1"): ("q0", "0", "R"),
            ("q0", "_"): ("qf", "_", "R"),
        },
        estado_inicial="q0",
        estados_finais={"qf"},
    )

    mt_teste.executar("101", max_passos=20, modo_exibicao="animado", atraso=0.5)