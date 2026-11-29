def words_in_sentence(sentence):
    # Estratégia alternativa: crivo implícito via verificação de divisibilidade
    # por ímpares até a raiz quadrada, em vez de um crivo de Eratóstenes.
    def _is_prime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        divisor = 3
        while divisor * divisor <= n:
            if n % divisor == 0:
                return False
            divisor += 2
        return True

    # Divide a sentença em palavras separadas por espaço, mantendo a ordem
    palavras = sentence.split(" ")
    selecionadas = [p for p in palavras if p and _is_prime(len(p))]
    return " ".join(selecionadas)
