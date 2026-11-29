import pytest
from alvo import flip_case


# R1 — Para uma string dada, caracteres minúsculos viram maiúsculos e
# caracteres maiúsculos viram minúsculos.

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_somente_maiusculas_viram_minusculas():
    assert flip_case('XYZ') == 'xyz'


def test_r1_alternancia_entre_maiusculas_e_minusculas():
    assert flip_case('aBcD') == 'AbCd'


def test_r1_string_vazia_retorna_string_vazia():
    # Fronteira: entrada sem caracteres
    assert flip_case('') == ''


def test_r1_um_unico_caractere_minusculo():
    # Fronteira: menor entrada não vazia
    assert flip_case('a') == 'A'


def test_r1_um_unico_caractere_maiusculo():
    assert flip_case('A') == 'a'


@pytest.mark.parametrize("entrada, esperado", [
    ('123', '123'),
    ('!?.', '!?.'),
    (' ', ' '),
])
def test_r1_caracteres_sem_caixa_permanecem_inalterados(entrada, esperado):
    # Dígitos, pontuação e espaços não possuem caixa e não devem ser alterados
    assert flip_case(entrada) == esperado


def test_r1_mistura_com_caracteres_sem_caixa():
    assert flip_case('Ab1 Cd!') == 'aB1 cD!'


def test_r1_aplicar_duas_vezes_retorna_original():
    # Propriedade: inverter duas vezes retorna a string original
    original = 'MiXeD Case 123'
    assert flip_case(flip_case(original)) == original
