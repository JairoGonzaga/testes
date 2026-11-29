from typing import List


def parse_music(music_string: str) -> List[int]:
    """ Input to this function is a string representing musical notes in a special ASCII format.
    Your task is to parse this string and return list of integers corresponding to how many beats does each
    not last.

    Here is a legend:
    'o' - whole note, lasts four beats
    'o|' - half note, lasts two beats
    '.|' - quater note, lasts one beat

    >>> parse_music('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    # Exemplos resolvidos à mão:
    # "o"            -> 'o' sozinho = 4            -> [4]
    # "o| .|"        -> 'o|' = 2, '.|' = 1         -> [2, 1]
    # "o o| .| o o"  -> 4, 2, 1, 4, 4              -> [4, 2, 1, 4, 4]
    #
    # Estratégia: tokenizar pelos espaços; cada token é uma nota.
    # 'o|' -> 2, '.|' -> 1, 'o' -> 4.
    durations = {"o": 4, "o|": 2, ".|": 1}
    result: List[int] = []
    for token in music_string.split():
        result.append(durations[token])
    return result
