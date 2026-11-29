def select_words(s, n):
    # Estratégia alternativa: uso de expressão regular para dividir em palavras
    # e de uma contagem por subtração de vogais/não-letras, em vez de checar
    # diretamente cada caractere contra um conjunto de consoantes.
    import re

    if not s:
        return []

    vowels = set("aeiouAEIOU")

    def count_consonants(word):
        # Consoante = letra que não é vogal (entrada contém apenas letras e espaços)
        letters = sum(1 for ch in word if ch.isalpha())
        vowel_count = sum(1 for ch in word if ch in vowels)
        return letters - vowel_count

    words = re.findall(r"\S+", s)
    return [w for w in words if count_consonants(w) == n]
