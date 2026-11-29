import pytest
from typing import Any, List

from alvo import filter_integers


# R1: Filtra uma lista de valores Python arbitrários mantendo apenas inteiros.


def test_r1_exemplo_docstring_mistura_str_float_int():
    # Exemplo da docstring: ['a', 3.14, 5] -> [5]
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_exemplo_docstring_mistura_varios_tipos():
    # Exemplo da docstring: [1, 2, 3, 'abc', {}, []] -> [1, 2, 3]
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_integers([]) == []


def test_r1_lista_so_com_inteiros_retorna_todos_na_mesma_ordem():
    assert filter_integers([3, 1, 2]) == [3, 1, 2]


def test_r1_lista_sem_inteiros_retorna_lista_vazia():
    assert filter_integers(['a', 'b', 1.5, None, [], {}, ()]) == []


def test_r1_preserva_ordem_original_dos_inteiros():
    assert filter_integers([5, 'x', 1, 9.0, 3]) == [5, 1, 3]


def test_r1_preserva_duplicatas():
    assert filter_integers([2, 2, 'a', 2]) == [2, 2, 2]


def test_r1_preserva_inteiros_negativos_e_zero():
    assert filter_integers([-1, 0, 1, -100]) == [-1, 0, 1, -100]


def test_r1_valores_limite_inteiros_grandes():
    grande = 10 ** 30
    assert filter_integers([grande, -grande]) == [grande, -grande]


# Valores-limite de tipo: bool é subclasse de int em Python, então é aceito.

def test_r1_bool_true_e_aceito_como_int_por_isinstance():
    assert filter_integers([True, 1]) == [True, 1]


def test_r1_bool_false_e_aceito_como_int_por_isinstance():
    assert filter_integers([False, 0]) == [False, 0]


def test_r1_bool_misturado_com_inteiros_preserva_todos():
    resultado = filter_integers([True, 'a', False, 7])
    assert resultado == [True, False, 7]
    assert resultado[0] is True
    assert resultado[1] is False


# Floats que representam valores inteiros NÃO são aceitos.

def test_r1_float_inteiro_equivalente_nao_e_aceito():
    assert filter_integers([1.0, 2.0, 3]) == [3]


def test_r1_float_nao_inteiro_nao_e_aceito():
    assert filter_integers([3.14, 0.5, 7]) == [7]


def test_r1_float_nan_e_infinito_nao_sao_aceitos():
    assert filter_integers([float('nan'), float('inf'), -float('inf'), 4]) == [4]


# Strings que parecem números não são aceitas.

def test_r1_string_numerica_nao_e_aceita():
    assert filter_integers(['1', '42', '-3', 8]) == [8]


# Complex, Decimal e Fraction não são int.

def test_r1_complex_nao_e_aceito():
    assert filter_integers([1 + 0j, 2]) == [2]


def test_r1_decimal_e_fraction_nao_sao_aceitos():
    from decimal import Decimal
    from fractions import Fraction
    assert filter_integers([Decimal('5'), Fraction(5, 1), 5]) == [5]


# Tipos de contêineres e None não são aceitos.

def test_r1_none_nao_e_aceito():
    assert filter_integers([None, 0, None]) == [0]


def test_r1_contêineres_aninhados_com_inteiros_nao_sao_expandidos():
    assert filter_integers([[1, 2], (3, 4), {5: 6}, {7}, 8]) == [8]


def test_r1_bytes_nao_sao_aceitos():
    assert filter_integers([b'1', bytearray(b'2'), 3]) == [3]


# Entradas com tipos de objetos próprios.

class _NaoInteiro:
    pass


class _ComoInt(int):
    pass


def test_r1_instancia_de_classe_customizada_nao_int_e_rejeitada():
    obj = _NaoInteiro()
    assert filter_integers([obj, 1]) == [1]


def test_r1_subclasse_de_int_e_aceita_e_preservada():
    sub = _ComoInt(10)
    resultado = filter_integers([sub, 'x', 20])
    assert resultado == [10, 20]
    assert isinstance(resultado[0], _ComoInt)


# Entradas inválidas: o código itera sobre `values`, então não-iteráveis levantam TypeError.

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        filter_integers(None)


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        filter_integers(42)


def test_r1_entrada_float_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        filter_integers(3.14)


# Iteráveis que não são listas também são percorridos.

def test_r1_tupla_e_aceita_como_iteravel():
    assert filter_integers((1, 'a', 2)) == [1, 2]


def test_r1_string_como_iteravel_retorna_lista_vazia():
    # Cada caractere é uma str, nenhum é int.
    assert filter_integers('123') == []


def test_r1_dict_itera_sobre_as_chaves():
    assert filter_integers({1: 'a', 'b': 2, 3: 'c'}) == [1, 3]


def test_r1_set_de_inteiros_retorna_lista_com_todos_os_elementos():
    resultado = filter_integers({1, 2, 3, 'x'})
    assert sorted(resultado) == [1, 2, 3]
    assert isinstance(resultado, list)


def test_r1_gerador_e_consumido_e_filtrado():
    gerador = (x for x in [1, 'a', 2, 3.0, 4])
    assert filter_integers(gerador) == [1, 2, 4]


# Verificação de tipo do retorno.

def test_r1_retorno_e_sempre_lista_mesmo_com_entrada_tupla():
    assert isinstance(filter_integers((1, 2)), list)


def test_r1_retorno_e_nova_lista_nao_altera_entrada():
    entrada: List[Any] = [1, 'a', 2]
    original = list(entrada)
    resultado = filter_integers(entrada)
    assert entrada == original
    assert resultado is not entrada
