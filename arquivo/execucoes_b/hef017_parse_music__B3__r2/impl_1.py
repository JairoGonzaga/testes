from typing import List


def parse_music(music_string: str) -> List[int]:
    """Parse a string of ASCII musical notes and return the beats each note lasts.

    Legend:
        'o'  - whole note, lasts four beats
        'o|' - half note, lasts two beats
        '.|' - quarter note, lasts one beat
    """
    beats = []
    for token in music_string.split():
        if token == 'o':
            beats.append(4)
        elif token == 'o|':
            beats.append(2)
        elif token == '.|':
            beats.append(1)
    return beats
