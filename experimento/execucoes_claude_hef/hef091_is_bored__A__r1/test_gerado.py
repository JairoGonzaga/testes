import pytest
from alvo import is_bored


# R1 — Contagem de sentenças que começam com a palavra "I",
# delimitadas por '.', '?' ou '!'.

def test_r1_exemplo_sem_tedio_retorna_zero():
    # R1: nenhuma sentença começa com "I"
    assert is_bored("Hello world") == 0


def test_r1_exemplo_com_um_tedio_retorna_um():
    # R1: a última sentença começa com "I"
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_string_vazia_retorna_zero():
    # R1: sem sentenças, não há tédio
    assert is_bored("") == 0


def test_r1_palavra_I_isolada_e_uma_sentenca():
    # R1: "I" sozinho, sem delimitador, forma uma sentença que começa com "I"
    assert is_bored("I") == 1


def test_r1_sentenca_comeca_com_I_apos_ponto():
    # R1: sentença iniciada por "I" após '.'
    assert is_bored("It rains. I am sad.") == 1


def test_r1_sentenca_comeca_com_I_apos_interrogacao():
    # R1: sentença iniciada por "I" após '?'
    assert is_bored("Are you there? I am here") == 1


def test_r1_sentenca_comeca_com_I_apos_exclamacao():
    # R1: sentença iniciada por "I" após '!'
    assert is_bored("Wow! I cannot believe it") == 1


def test_r1_varios_delimitadores_contam_todas_as_sentencas_iniciadas_por_I():
    # R1: todas as sentenças iniciadas por "I" são contadas
    assert is_bored("I like it. I love it! I hate it? No") == 3


def test_r1_palavra_comecando_com_I_mas_nao_igual_nao_conta():
    # R1: a sentença deve começar com a palavra "I", não com texto que apenas inicia por "I"
    assert is_bored("Iceland is cold. It is nice") == 0


def test_r1_palavra_I_no_meio_da_sentenca_nao_conta():
    # R1: "I" fora do início da sentença não conta
    assert is_bored("Yesterday I went out. Today is fine") == 0


def test_r1_sentenca_iniciada_por_I_com_espacos_iniciais_conta():
    # R1: espaços antes da palavra "I" não impedem que a sentença comece com "I"
    assert is_bored("Hello.   I am bored") == 1


def test_r1_delimitadores_consecutivos_nao_geram_contagem_extra():
    # R1: delimitadores consecutivos sem palavra "I" não contam
    assert is_bored("Hello... world!!! ok??") == 0
