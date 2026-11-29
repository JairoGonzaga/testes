from typing import List


def parse_music(music_string: str) -> List[int]:
    """Parse a string of ASCII musical notes and return the beat duration of each note.

    Legend:
        'o'  - whole note, lasts four beats
        'o|' - half note, lasts two beats
        '.|' - quarter note, lasts one beat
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
