class Fita:
    """Simula a fita infinita bidirecional da Máquina de Turing."""

    def __init__(self, palavra_entrada: str, simbolo_branco: str = "_"):
        self.branco = simbolo_branco
        # Cada posição inteira guarda um símbolo: {0: 'a', 1: 'b', ...}
        self.celulas = {indice: letra for indice, letra in enumerate(palavra_entrada)}

    def ler(self, posicao: int) -> str:
        # Se a célula nunca foi visitada, ela contém o símbolo branco (B)
        return self.celulas.get(posicao, self.branco)

    def escrever(self, posicao: int, simbolo: str) -> None:
        self.celulas[posicao] = simbolo

    def conteudo_final(self) -> str:
        """Retorna a cadeia escrita na fita sem os espaços brancos das bordas."""
        if not self.celulas:
            return ""
        menor_pos = min(self.celulas.keys())
        maior_pos = max(self.celulas.keys())
        texto = "".join(self.ler(i) for i in range(menor_pos, maior_pos + 1))
        return texto.strip(self.branco)

    def desenhar(self, cabecote: int, margem: int = 8) -> str:
        """Gera a visualização da fita ao redor do cabeçote com o ponteiro '^'."""
        inicio = cabecote - margem
        fim = cabecote + margem

        # Monta as células visíveis: [_] [_] [a] [b] ...
        linha_celulas = " ".join(f"[{self.ler(i)}]" for i in range(inicio, fim + 1))

        # Cada célula ocupa 4 caracteres: '[x] '. O '+ 1' centraliza o '^' no símbolo.
        espacos = (cabecote - inicio) * 4 + 1
        linha_ponteiro = " " * espacos + "^"

        return f"{linha_celulas}\n{linha_ponteiro}"


# Bloco de teste rápido (roda apenas se você executar este arquivo diretamente)
if __name__ == "__main__":
    fita_teste = Fita("abc")
    print("Estado inicial (cabeçote no 0):")
    print(fita_teste.desenhar(0))

    fita_teste.escrever(0, "X")
    print("\nApós escrever 'X' na posição 0 e mover cabeçote para -1 (esquerda):")
    print(fita_teste.desenhar(-1))