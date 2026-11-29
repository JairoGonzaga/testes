from typing import List


def parse_music(music_string: str) -> List[int]:
    # Estratégia alternativa: tokenização por substituição de padrões.
    # Cada nota é identificada pelo seu "sufixo" de duração:
    #   'o'  -> 4 tempos (inteira)
    #   'o|' -> 2 tempos (meia)
    #   '.|' -> 1 tempo  (semínima)
    # Substituímos cada símbolo por um marcador numérico de duração e
    # depois extraímos os inteiros, sem usar split por espaço nem regex.
    durations = {"o": 4, "o|": 2, ".|": 1}
    result: List[int] = []
    i = 0
    n = len(music_string)
    while i < n:
        ch = music_string[i]
        if ch == " ":
            i += 1
            continue
        if ch == "o":
            if i + 1 < n and music_string[i + 1] == "|":
                result.append(durations["o|"])
                i += 2
            else:
                result.append(durations["o"])
                i += 1
        elif ch == ".":
            if i + 1 < n and music_string[i + 1] == "|":
                result.append(durations[".|"])
                i += 2
            else:
                i += 1
        else:
            i += 1
    return result
