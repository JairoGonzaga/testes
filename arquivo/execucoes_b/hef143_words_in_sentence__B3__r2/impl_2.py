def words_in_sentence(sentence):
    # Estratégia alternativa: primalidade via crivo de Eratóstenes pré-computado
    # até 100 (comprimento máximo de sentence), em vez de checagem por divisão.
    _LIMIT = 100
    _sieve = [False, False] + [True] * (_LIMIT - 1)
    for i in range(2, int(_LIMIT ** 0.5) + 1):
        if _sieve[i]:
            for j in range(i * i, _LIMIT + 1, i):
                _sieve[j] = False

    def _is_prime_length(n):
        return 0 <= n <= _LIMIT and _sieve[n]

    # Separa apenas por espaço, preservando a ordem original
    words = [w for w in sentence.split(" ") if w != ""]
    kept = [w for w in words if _is_prime_length(len(w))]
    return " ".join(kept)
