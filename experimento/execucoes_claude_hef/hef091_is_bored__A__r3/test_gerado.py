import pytest
from alvo import is_bored


# R1 — Contagem de frases que começam com a palavra "I".
# Frases são delimitadas por '.', '?' ou '!'.

def test_r1_sem_frases_iniciadas_por_i_retorna_zero():
    # Exemplo da docstring
    assert is_bored("Hello world") == 0


def test_r1_uma_frase_iniciada_por_i_retorna_um():
    # Exemplo da docstring
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_frase_iniciada_por_i_sem_delimitador_final():
    assert is_bored("I am bored") == 1


def test_r1_contagem_com_multiplas_frases_iniciadas_por_i():
    assert is_bored("I am here. I am bored. I want to leave") == 3


def test_r1_delimitador_ponto_de_interrogacao_separa_frases():
    assert is_bored("Are you ok? I am bored") == 1


def test_r1_delimitador_ponto_de_exclamacao_separa_frases():
    assert is_bored("Wow! I am bored") == 1


def test_r1_misto_de_delimitadores_conta_corretamente():
    assert is_bored("I am here! Are you there? I am bored.") == 2


def test_r1_palavra_i_no_meio_da_frase_nao_conta():
    assert is_bored("Today I went home. Nothing happened") == 0


def test_r1_palavra_que_comeca_com_i_nao_conta():
    # "It" começa com 'I' mas não é a palavra "I"
    assert is_bored("It is raining. Itself is fine") == 0


def test_r1_frase_iniciada_por_i_apos_delimitador_sem_espaco():
    assert is_bored("Hello.I am bored") == 1


def test_r1_frase_iniciada_por_i_com_espacos_iniciais():
    assert is_bored("Hello world.   I am bored") == 1


def test_r1_string_vazia_retorna_zero():
    assert is_bored("") == 0


def test_r1_somente_delimitadores_retorna_zero():
    assert is_bored("...?!") == 0


def test_r1_apenas_a_palavra_i_como_frase_conta():
    assert is_bored("I") == 1


def test_r1_apenas_a_palavra_i_seguida_de_delimitador():
    assert is_bored("I.") == 1


def test_r1_palavra_i_minuscula_nao_conta():
    # A regra define a palavra "I" (maiúscula); "i" minúsculo não é verificado como boredom
    assert is_bored("i am bored") == 0
