def unique(l: list):
    """Return sorted unique elements in a list
    >>> unique([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [0, 2, 3, 5, 9, 123]
    """
    # Estratégia alternativa: construir uma árvore de busca binária
    # e percorrê-la em ordem (in-order), sem usar set() nem sorted().

    class _No:
        __slots__ = ("valor", "esq", "dir")

        def __init__(self, valor):
            self.valor = valor
            self.esq = None
            self.dir = None

    def _inserir(raiz, valor):
        if raiz is None:
            return _No(valor)
        atual = raiz
        while True:
            if valor == atual.valor:
                return raiz  # duplicata: ignora
            if valor < atual.valor:
                if atual.esq is None:
                    atual.esq = _No(valor)
                    return raiz
                atual = atual.esq
            else:
                if atual.dir is None:
                    atual.dir = _No(valor)
                    return raiz
                atual = atual.dir

    def _percorrer_em_ordem(raiz, saida):
        pilha = []
        atual = raiz
        while pilha or atual is not None:
            while atual is not None:
                pilha.append(atual)
                atual = atual.esq
            atual = pilha.pop()
            saida.append(atual.valor)
            atual = atual.dir
        return saida

    raiz = None
    for item in l:
        raiz = _inserir(raiz, item)

    return _percorrer_em_ordem(raiz, [])
