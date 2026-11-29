def encode(message):
    vowels = "aeiouAEIOU"
    result = []
    for ch in message:
        if ch.isalpha():
            if ch in vowels:
                shifted = chr(ord(ch.lower()) + 2)
                # Após trocar a vogal, o caso é invertido:
                # minúscula original -> maiúscula, maiúscula original -> minúscula
                new_ch = shifted.upper() if ch.islower() else shifted.lower()
            else:
                new_ch = ch.swapcase()
            result.append(new_ch)
        else:
            result.append(ch)
    return ''.join(result)
