from bisect import bisect_left


class NoArvoreB:
    """Representa um nó de uma Árvore B."""

    def __init__(self, grau_minimo, folha=True):
        self.grau_minimo = grau_minimo
        self.folha = folha
        self.chaves = []
        self.filhos = []


class ArvoreB:
    """
    Implementação de Árvore B.

    O grau mínimo determina a quantidade de chaves
    e filhos que cada nó pode armazenar.
    """

    def __init__(self, grau_minimo=2):
        if grau_minimo < 2:
            raise ValueError("O grau mínimo deve ser pelo menos 2.")

        self.grau_minimo = grau_minimo
        self.raiz = NoArvoreB(grau_minimo)

    def buscar(self, valor, no=None):
        """Busca um valor na árvore."""
        if no is None:
            no = self.raiz

        indice = bisect_left(no.chaves, valor)

        if indice < len(no.chaves) and no.chaves[indice] == valor:
            return True

        if no.folha:
            return False

        return self.buscar(valor, no.filhos[indice])

    def inserir(self, valor):
        """Insere um valor, evitando chaves duplicadas."""
        if self.buscar(valor):
            print(f"Valor {valor} já existe. Inserção ignorada.")
            return

        raiz = self.raiz
        limite = 2 * self.grau_minimo - 1

        if len(raiz.chaves) == limite:
            nova_raiz = NoArvoreB(self.grau_minimo, folha=False)
            nova_raiz.filhos.append(raiz)
            self._dividir_filho(nova_raiz, 0)
            self.raiz = nova_raiz

        self._inserir_no_nao_cheio(self.raiz, valor)

    def _dividir_filho(self, pai, indice):
        """Divide um filho cheio e promove a chave mediana ao pai."""
        grau = self.grau_minimo
        filho = pai.filhos[indice]

        novo_no = NoArvoreB(grau, folha=filho.folha)
        mediana = filho.chaves[grau - 1]

        novo_no.chaves = filho.chaves[grau:]
        filho.chaves = filho.chaves[:grau - 1]

        if not filho.folha:
            novo_no.filhos = filho.filhos[grau:]
            filho.filhos = filho.filhos[:grau]

        pai.filhos.insert(indice + 1, novo_no)
        pai.chaves.insert(indice, mediana)

        print(f"DIVISÃO DE NÓ: chave {mediana} promovida ao pai.")

    def _inserir_no_nao_cheio(self, no, valor):
        """Insere um valor em um nó que não está cheio."""
        indice = len(no.chaves) - 1

        if no.folha:
            no.chaves.insert(bisect_left(no.chaves, valor), valor)
            print(f"Valor {valor} inserido.")
            return

        while indice >= 0 and valor < no.chaves[indice]:
            indice -= 1

        indice += 1
        limite = 2 * self.grau_minimo - 1

        if len(no.filhos[indice].chaves) == limite:
            self._dividir_filho(no, indice)

            if valor > no.chaves[indice]:
                indice += 1

        self._inserir_no_nao_cheio(no.filhos[indice], valor)

    def percorrer(self, no=None, resultado=None):
        """Retorna as chaves em ordem crescente."""
        if resultado is None:
            resultado = []

        if no is None:
            no = self.raiz

        for i, chave in enumerate(no.chaves):
            if not no.folha:
                self.percorrer(no.filhos[i], resultado)
            resultado.append(chave)

        if not no.folha:
            self.percorrer(no.filhos[-1], resultado)

        return resultado

    def exibir(self, no=None, nivel=0):
        """Mostra a organização da árvore no terminal."""
        if no is None:
            no = self.raiz

        print("  " * nivel + f"Nível {nivel}: {no.chaves}")

        for filho in no.filhos:
            self.exibir(filho, nivel + 1)


if __name__ == "__main__":
    arvore = ArvoreB(grau_minimo=2)
    valores = [10, 20, 5, 6, 12, 30, 7, 17]

    print("=" * 45)
    print("DEMONSTRAÇÃO DE ÁRVORE B")
    print("=" * 45)

    print("\nINSERINDO VALORES:")
    for valor in valores:
        arvore.inserir(valor)

    print("\nESTRUTURA FINAL DA ÁRVORE:")
    arvore.exibir()

    print("\nPERCURSO EM ORDEM:")
    print(arvore.percorrer())

    print("\nTESTANDO BUSCAS:")
    for valor in [17, 99, 10, 30]:
        resultado = arvore.buscar(valor)
        status = "ENCONTRADO" if resultado else "NÃO ENCONTRADO"
        print(f"Buscar {valor}: {status}")
