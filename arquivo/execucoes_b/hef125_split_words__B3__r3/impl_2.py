def split_words(txt):
    # Estratégia: classificar a string em uma das três regras por contagem,
    # e aplicar a regra correspondente usando operações de conjunto/ordem.

    def _has_whitespace(s):
        # Qualquer caractere de espaço em branco (espaço, tab, nova linha etc.)
        return any(c.isspace() for c in s)

    def _has_comma(s):
        return "," in s

    def _odd_order_lower_count(s):
        # Conta letras minúsculas 'a'..'z' cujo índice (ord - ord('a')) é ímpar
        return sum(
            1
            for c in s
            if "a" <= c <= "z" and (ord(c) - ord("a")) % 2 == 1
        )

    if _has_whitespace(txt):
        # Divide sobre qualquer espaço em branco, descartando vazios
        return txt.split()
    if _has_comma(txt):
        # Divide sobre vírgulas, preservando a ordem
        return txt.split(",")
    return _odd_order_lower_count(txt)
