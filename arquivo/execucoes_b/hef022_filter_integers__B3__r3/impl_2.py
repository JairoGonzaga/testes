from typing import List, Any


def filter_integers(values: List[Any]) -> List[int]:
    """ Filter given list of any python values only for integers
    >>> filter_integers(['a', 3.14, 5])
    [5]
    >>> filter_integers([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
    """
    # Estratégia alternativa: usar filter() com um predicado baseado em
    # type() exato (exclui bool, pois bool é subclasse de int mas não é
    # um "inteiro" no sentido de valores Python puros aqui).
    def _is_plain_int(item: Any) -> bool:
        return type(item) is int

    return list(filter(_is_plain_int, values))
