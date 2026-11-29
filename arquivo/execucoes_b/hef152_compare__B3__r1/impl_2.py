def compare(game, guess):
    # Estratégia alternativa: mapear cada par (score, palpite) para o erro
    # absoluto via map + zip, em vez de um laço indexado explícito.
    def _erro(par):
        acerto, palpite = par
        return abs(palpite - acerto)

    return list(map(_erro, zip(game, guess)))
