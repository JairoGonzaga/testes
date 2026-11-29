def flip_case(string: str) -> str:
    # Estratégia diferente do óbvio: mapeamento caractere a caractere
    # usando a tabela de tradução gerada a partir de str.swapcase-like
    # construção explícita: para cada caractere, decide se é maiúsculo
    # ou minúsculo e aplica a conversão correspondente.
    partes = []
    for ch in string:
        if ch.islower():
            partes.append(ch.upper())
        elif ch.isupper():
            partes.append(ch.lower())
        else:
            partes.append(ch)
    return "".join(partes)
