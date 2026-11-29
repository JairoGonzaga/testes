def get_closest_vowel(word):
    vowels = "aeiouAEIOU"
    # Ler de trás para frente, ignorando a última posição (não conta como "entre").
    # Procuramos o primeiro padrão consoante-vogal-consoante, varrendo da direita.
    n = len(word)

    def is_vowel(ch):
        return ch in vowels

    def is_consonant(ch):
        return ch.isalpha() and not is_vowel(ch)

    # Índice i é candidato se está entre 1 e n-2 (não é início nem fim),
    # é vogal, e os vizinhos imediatos são consoantes.
    for i in range(n - 2, 0, -1):
        if is_vowel(word[i]) and is_consonant(word[i - 1]) and is_consonant(word[i + 1]):
            return word[i]
    return ""
