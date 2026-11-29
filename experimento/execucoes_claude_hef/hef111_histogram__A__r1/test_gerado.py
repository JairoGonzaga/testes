import pytest
from alvo import histogram


# R1 — Casos de exemplo da docstring

def test_r1_letras_distintas_todas_com_contagem_um():
    # R1: 'a b c' -> cada letra aparece uma vez, todas retornadas
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_empate_retorna_todas_as_letras_mais_repetidas():
    # R1: 'a b b a' -> 'a' e 'b' empatam com 2 ocorrências
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_empate_com_letra_menos_frequente_excluida():
    # R1: 'a b c a b' -> 'c' tem 1 ocorrência, não é máxima; retornam 'a' e 'b'
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_letra_unica_com_maior_repeticao():
    # R1: 'b b b b a' -> apenas 'b' tem a maior contagem (4)
    assert histogram('b b b b a') == {'b': 4}


def test_r1_string_vazia_retorna_dicionario_vazio():
    # R1: '' -> {}
    assert histogram('') == {}


# R1 — Cobertura complementar das regras de contagem e empate

def test_r1_uma_unica_letra_retorna_contagem_um():
    # R1: uma única letra aparece uma vez -> é a de maior repetição
    assert histogram('a') == {'a': 1}


def test_r1_uma_letra_repetida_varias_vezes():
    # R1: a mesma letra repetida -> contagem total da letra
    assert histogram('x x x x x') == {'x': 5}


def test_r1_tres_letras_empatadas_todas_retornadas():
    # R1: várias letras empatadas no máximo são todas retornadas
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_maximo_nao_e_necessariamente_primeira_letra():
    # R1: a letra de maior repetição pode estar em qualquer posição
    assert histogram('a b c c c') == {'c': 3}


def test_r1_letras_empatadas_no_maximo_com_outras_menores():
    # R1: apenas as letras com contagem igual ao máximo devem aparecer
    assert histogram('a a b b b c') == {'b': 3}
