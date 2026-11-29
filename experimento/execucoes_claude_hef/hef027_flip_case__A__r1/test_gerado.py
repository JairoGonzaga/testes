import pytest
from alvo import flip_case


# R1 — Para uma string dada, caracteres minúsculos viram maiúsculos e vice-versa.

def test_r1_exemplo_da_docstring():
    # Caso da própria docstring: 'Hello' -> 'hELLO'
    assert flip_case('Hello') == 'hELLO'


def test_r1_somente_minusculas_viram_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_somente_maiusculas_viram_minusculas():
    assert flip_case('XYZ') == 'xyz'


def test_r1_mistura_alternada():
    assert flip_case('aBcD') == 'AbCd'


def test_r1_inverte_duas_vezes_retorna_original():
    original = 'Hello World'
    assert flip_case(flip_case(original)) == original


def test_r1_string_vazia():
    # Fronteira: string vazia não tem caracteres a inverter
    assert flip_case('') == ''


def test_r1_caracteres_sem_caixa_permanecem_inalterados():
    # Dígitos e símbolos não possuem caixa; devem permanecer iguais
    assert flip_case('123!@#') == '123!@#'


def test_r1_mistura_letras_e_nao_letras():
    assert flip_case('a1B2c3') == 'A1b2C3'


def test_r1_espacos_permanecem_inalterados():
    assert flip_case('Hi There') == 'hI tHERE'
