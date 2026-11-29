from typing import List


def parse_music(music_string: str) -> List[int]:
    """Converte uma string de notas musicais em lista de duração em batidas.

    'o' -> 4 batidas, 'o|' -> 2 batidas, '.|' -> 1 batida.
    """
    beats_by_token = {
        'o': 4,
        'o|': 2,
        '.|': 1,
    }
    result: List[int] = []
    for token in music_string.split():
        result.append(beats_by_token[token])
    return result
