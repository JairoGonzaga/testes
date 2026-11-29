from typing import List


def parse_music(music_string: str) -> List[int]:
    # Estratégia alternativa: substituir cada símbolo de duração por um
    # marcador único via tabela de tradução e contar pelos marcadores.
    # Ordem importa: 'o|' e '.|' devem ser tratados antes de 'o' isolado.
    markers = {"o|": "H", ".|": "Q", "o": "W"}
    beats = {"W": 4, "H": 2, "Q": 1}

    # Substitui os tokens de duração (mais longos primeiro) por marcadores.
    encoded = music_string
    for token in ("o|", ".|", "o"):
        encoded = encoded.replace(token, markers[token])

    # Cada marcador restante corresponde a uma nota; espaços são separadores.
    result: List[int] = []
    for ch in encoded:
        if ch in beats:
            result.append(beats[ch])
    return result
