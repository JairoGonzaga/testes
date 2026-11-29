def get_closest_vowel(word):
    vowels = "aeiouAEIOU"

    def is_consonant(ch):
        return ch.isalpha() and ch not in vowels

    # Percorre da direita para a esquerda, ignorando a última posição
    # (vogal no fim não conta) e a primeira (vogal no início não conta).
    # Procura o primeiro padrão: consoante, vogal, consoante.
    for i in range(len(word) - 2, 0, -1):
        if word[i] in vowels and is_consonant(word[i - 1]) and is_consonant(word[i + 1]):
            return word[i]
    return ""
