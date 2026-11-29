from typing import List


def parse_music(music_string: str) -> List[int]:
    # Estratégia alternativa: tokenização por substituição de padrões.
    # Cada símbolo é mapeado para sua duração ao substituir a notação
    # ASCII por um marcador de duração, e então contamos os marcadores
    # na ordem em que aparecem.
    #
    # Legenda:
    #   'o'  -> 4 batidas (inteira)
    #   'o|' -> 2 batidas (meia)
    #   '.|' -> 1 batida  (semínima)
    #
    # Como 'o|' contém 'o', a substituição de 'o|' deve ocorrer antes
    # da de 'o'. Usamos marcadores de um único caractere para evitar
    # colisões com os próprios símbolos da notação.
    durations = {"4": 4, "2": 2, "1": 1}
    encoded = music_string.replace("o|", "2").replace(".|", "1").replace("o", "4")

    # Ignora qualquer caractere que não seja um marcador de duração
    # (espaços separadores, por exemplo).
    return [durations[ch] for ch in encoded if ch in durations]
