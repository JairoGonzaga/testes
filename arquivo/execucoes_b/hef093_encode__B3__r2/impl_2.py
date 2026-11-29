import string


def _build_translation_table():
    vowels = set("aeiouAEIOU")
    table = {}
    for ch in string.ascii_letters:
        swapped = ch.swapcase()
        if ch in vowels:
            # letra 2 posições à frente no alfabeto, com caixa invertida
            base = ord('a') if ch.islower() else ord('A')
            shifted = chr((ord(ch.lower()) - ord('a') + 2) % 26 + ord('a'))
            target = shifted.upper() if ch.islower() else shifted.lower()
            table[ord(ch)] = target
        else:
            table[ord(ch)] = swapped
    return str.maketrans({chr(k): v for k, v in table.items()})


_TRANSLATION = _build_translation_table()


def encode(message):
    return message.translate(_TRANSLATION)
