import pytest

from alvo import histogram


# R1 — Retorna dicionário com a(s) letra(s) de maior ocorrência e sua contagem.
# Se várias letras empatarem na maior ocorrência, todas são retornadas.


def test_r1_letras_todas_distintas_retorna_contagem_um_para_cada():
    # Exemplo da docstring: todas com ocorrência 1 (empate total)
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_empate_entre_duas_letras_retorna_ambas():
    # Exemplo da docstring
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_empate_com_letras_de_menor_ocorrencia_excluidas():
    # Exemplo da docstring: 'c' tem ocorrência menor e não deve aparecer
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_unica_letra_com_maior_ocorrencia():
    # Exemplo da docstring: apenas 'b' tem a maior ocorrência
    assert histogram('b b b b a') == {'b': 4}


def test_r1_entrada_vazia_retorna_dicionario_vazio():
    # Exemplo da docstring
    assert histogram('') == {}


def test_r1_uma_unica_letra_retorna_essa_letra_com_contagem_um():
    # Caso-limite: uma única letra é a de maior ocorrência
    assert histogram('a') == {'a': 1}


def test_r1_uma_unica_letra_repetida_retorna_contagem_total():
    # Caso-limite: uma letra repetida várias vezes
    assert histogram('z z z') == {'z': 3}


def test_r1_tres_letras_empatadas_no_maximo_retornam_todas():
    # Empate com mais de duas letras na maior ocorrência
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_letra_de_maior_ocorrencia_nao_precisa_ser_a_primeira():
    # A letra mais frequente não precisa aparecer primeiro na string
    assert histogram('x y y y') == {'y': 3}


def test_r1_contagens_nao_empatadas_retornam_apenas_a_maxima():
    # Duas letras com contagens diferentes: apenas a de maior contagem
    assert histogram('a a a b b') == {'a': 3}
