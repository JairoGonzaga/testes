def select_words(s, n):
    """Retorna as palavras de s que contêm exatamente n consoantes, na ordem original."""
    vogais = set("aeiouAEIOU")

    def conta_consoantes(palavra):
        # Contagem via soma de expressões booleanas, em vez de um laço explícito
        return sum(1 for c in palavra if c.isalpha() and c not in vogais)

    # Divisão por espaços; split() sem argumento descarta sequências vazias
    palavras = s.split()
    return [p for p in palavras if conta_consoantes(p) == n]
