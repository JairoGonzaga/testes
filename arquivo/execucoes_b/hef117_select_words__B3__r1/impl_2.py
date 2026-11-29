def select_words(s, n):
    vowels = set("aeiouAEIOU")

    def count_consonants(word):
        # Conta consoantes contando letras que não são vogais, via soma geradora
        return sum(1 for ch in word if ch.isalpha() and ch not in vowels)

    # Divide por espaços; split() sem argumento ignora múltiplos espaços e vazios
    return [word for word in s.split() if count_consonants(word) == n]
