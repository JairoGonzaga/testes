import pytest
from alvo import histogram


# R1 — Contagem de letras separadas por espaço; retorna dict com as letras de
# maior ocorrência e suas contagens. Empates retornam todas as letras.

def test_r1_todas_letras_com_mesma_contagem_retornam_todas():
    # Exemplo da docstring: 'a b c' -> todas aparecem 1 vez
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_empate_entre_duas_letras_retorna_ambas():
    # Exemplo da docstring: 'a b b a' -> a e b aparecem 2 vezes
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_empate_com_letras_intercaladas_retorna_ambas():
    # Exemplo da docstring: 'a b c a b' -> a e b aparecem 2 vezes, c apenas 1
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_letra_unica_com_maior_repeticao_retorna_apenas_ela():
    # Exemplo da docstring: 'b b b b a' -> apenas b (4 vezes)
    assert histogram('b b b b a') == {'b': 4}


def test_r1_string_vazia_retorna_dicionario_vazio():
    # Exemplo da docstring: '' -> {}
    assert histogram('') == {}


def test_r1_letra_unica_repetida_retorna_essa_letra():
    assert histogram('a a a') == {'a': 3}


def test_r1_uma_unica_letra_retorna_contagem_um():
    assert histogram('z') == {'z': 1}


def test_r1_retorno_e_dicionario():
    assert isinstance(histogram('a b c'), dict)


def test_r1_multiplas_letras_empatadas_no_maximo_todas_retornadas():
    # Três letras empatadas com 2 ocorrências cada, uma com menos
    resultado = histogram('a b c a b c d')
    assert resultado == {'a': 2, 'b': 2, 'c': 2}
