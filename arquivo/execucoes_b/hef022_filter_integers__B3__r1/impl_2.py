from typing import List, Any


def filter_integers(values: List[Any]) -> List[int]:
    """ Filter given list of any python values only for integers
    >>> filter_integers(['a', 3.14, 5])
    [5]
    >>> filter_integers([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
    """
    # Estratégia alternativa: usar a fila de tipos via filter() com uma
    # predicado construído a partir de type(), excluindo bool explicitamente
    # (bool é subclasse de int, mas não é um "inteiro" de dados aqui).
    def _is_plain_int(item: Any) -> bool:
        return type(item) is int

    return list(filter(_is_plain_int, values))
