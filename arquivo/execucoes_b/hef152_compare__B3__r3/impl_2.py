def compare(game, guess):
    # Estratégia alternativa: mapeia cada par (score, palpite) para sua
    # distância via uma expressão de dupla redução com zip e map,
    # em vez do laço índice a índice mais comum.
    def _distance(pair):
        score, g = pair
        return 0 if score == g else abs(score - g)

    return list(map(_distance, zip(game, guess)))
