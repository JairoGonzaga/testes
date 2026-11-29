import pytest

from alvo import is_bored


# R1 — Contagem de frases que começam com a palavra "I".
# Frases são delimitadas por '.', '?' ou '!'.

def test_r1_sem_frases_iniciadas_por_i_retorna_zero():
    # R1: "Hello world" não contém frase iniciada por "I"
    assert is_bored("Hello world") == 0


def test_r1_exemplo_da_docstring_retorna_um():
    # R1: exemplo oficial da docstring
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_string_vazia_retorna_zero():
    # R1: sem frases, nenhuma pode começar com "I"
    assert is_bored("") == 0


def test_r1_uma_unica_frase_iniciada_por_i():
    # R1: frase única começando com "I"
    assert is_bored("I am bored") == 1


def test_r1_frase_iniciada_por_i_apos_ponto_de_interrogacao():
    # R1: '?' delimita frases
    assert is_bored("Are you there? I am bored") == 1


def test_r1_frase_iniciada_por_i_apos_ponto_de_exclamacao():
    # R1: '!' delimita frases
    assert is_bored("Wow! I am bored") == 1


def test_r1_delimitadores_variados_contam_todas_as_frases_com_i():
    # R1: múltiplas frases com "I" separadas por delimitadores distintos
    assert is_bored("I like it. I love it! I hate it? No") == 3


def test_r1_palavra_comecando_com_i_mas_nao_igual_a_i_nao_conta():
    # R1: a frase deve começar com a palavra "I", não apenas com a letra
    assert is_bored("Ice cream is great. Island life is good") == 0


def test_r1_palavra_i_no_meio_da_frase_nao_conta():
    # R1: "I" só conta no início da frase
    assert is_bored("The sky is blue. The sun is shining and I love this") == 0


def test_r1_frase_iniciada_por_minusculo_i_nao_conta():
    # R1: a palavra deve ser "I" (maiúscula); "i" minúsculo não é a palavra definida
    assert is_bored("i am bored") == 0


def test_r1_sentenca_terminando_sem_delimitador_ainda_conta():
    # R1: última frase sem delimitador final ainda é uma frase
    assert is_bored("Hello. I am here") == 1


def test_r1_multiplos_delimitadores_consecutivos_nao_geram_contagem_extra():
    # R1: delimitadores repetidos não devem criar frases "I" fantasmas
    assert is_bored("I...") == 1
    assert is_bored("...") == 0
