def encode(message):
    vowels = "aeiouAEIOU"
    result = []
    for ch in message:
        if ch.isalpha():
            if ch in vowels:
                shifted = chr(ord(ch) + 2)
                # Mantém o case: a letra 2 posições à frente, depois inverte o case
                result.append(shifted.swapcase())
            else:
                result.append(ch.swapcase())
        else:
            result.append(ch)
    return "".join(result)
