from typing import List, Any


def filter_integers(values: List[Any]) -> List[int]:
    """ Filter given list of any python values only for integers
    >>> filter_integers(['a', 3.14, 5])
    [5]
    >>> filter_integers([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
    """
    # Estratégia alternativa: uso de filter() com um predicado que distingue
    # inteiros de booleanos (bool é subclasse de int em Python, mas não é
    # um "inteiro" no sentido do problema) e de outros tipos.
    def _is_plain_int(item: Any) -> bool:
        return isinstance(item, int) and not isinstance(item, bool)

    return list(filter(_is_plain_int, values))
