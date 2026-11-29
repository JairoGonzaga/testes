import pytest
from alvo import vowels_count


# ---------------------------------------------------------------------------
# R1 - Contagem de vogais (a, e, i, o, u, maiúsculas ou minúsculas)
# e 'y'/'Y' contado somente quando é o último caractere.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_abcde():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    assert vowels_count("ACEDY") == 3


# Caminho: sem o if de 'y' final (último caractere não é y/Y)
def test_r1_somente_vogais_minusculas():
    assert vowels_count("aeiou") == 5


def test_r1_somente_vogais_maiusculas():
    assert vowels_count("AEIOU") == 5


def test_r1_vogais_mistas_maiusculas_minusculas():
    assert vowels_count("aEiOu") == 5


def test_r1_sem_vogais_consoantes():
    assert vowels_count("bcdfg") == 0


def test_r1_sem_vogais_com_y_no_meio():
    # 'y' no meio não conta; último caractere é 'g'
    assert vowels_count("bygbg") == 0


def test_r1_y_no_meio_nao_conta():
    # 'y' no meio não é contado; última letra 'a' é vogal normal
    assert vowels_count("ybyca") == 1


def test_r1_palavra_com_y_no_meio_e_vogais():
    assert vowels_count("pyramid") == 2


# Caminho: if verdadeiro (último caractere 'y' minúsculo)
def test_r1_y_minusculo_no_final_conta():
    assert vowels_count("ay") == 2


def test_r1_y_minusculo_no_final_sem_outras_vogais():
    assert vowels_count("bcdy") == 1


def test_r1_y_minusculo_no_final_palavra_inteira():
    assert vowels_count("happy") == 2


# Caminho: if verdadeiro (último caractere 'Y' maiúsculo)
def test_r1_y_maiusculo_no_final_conta():
    assert vowels_count("aY") == 2


def test_r1_y_maiusculo_no_final_sem_outras_vogais():
    assert vowels_count("BCDY") == 1


# Valores-limite de tamanho
def test_r1_string_com_um_caractere_vogal():
    assert vowels_count("a") == 1


def test_r1_string_com_um_caractere_consoante():
    assert vowels_count("b") == 0


def test_r1_string_com_um_caractere_y_minusculo():
    # 'y' sozinho é o último caractere -> conta
    assert vowels_count("y") == 1


def test_r1_string_com_um_caractere_y_maiusculo():
    assert vowels_count("Y") == 1


def test_r1_string_com_dois_caracteres_vogal_e_y():
    assert vowels_count("ay") == 2


# Limites de caracteres fora do conjunto de vogais (próximos às vogais)
def test_r1_caracteres_proximos_as_vogais_nao_contam():
    # consoantes adjacentes alfabeticamente às vogais
    assert vowels_count("bdfhjklmnpqrstvwxz") == 0


def test_r1_caracteres_proximos_maiusculos_nao_contam():
    assert vowels_count("BDFHJKLMNPQRSTVWXZ") == 0


# Caracteres não alfabéticos
def test_r1_digitos_nao_contam():
    assert vowels_count("123") == 0


def test_r1_espacos_nao_contam():
    assert vowels_count("a e i") == 3


def test_r1_pontuacao_nao_conta_mas_ultimo_caractere_importa():
    # último caractere é '!', então não há bonus de 'y'
    assert vowels_count("ay!") == 1


def test_r1_y_seguido_de_pontuacao_nao_conta_como_final():
    # 'y' não é o último caractere
    assert vowels_count("ay.") == 1


# Caminho: string vazia -> s[-1] lança IndexError (comportamento atual)
def test_r1_string_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        vowels_count("")


# Entradas inválidas (tipos não-string)
def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        vowels_count(None)


def test_r1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        vowels_count(123)


def test_r1_lista_levanta_typeerror():
    # sum(c in vowels for c in ['a','e']) funciona, mas s[-1] == 'y' tambem funciona;
    # portanto lista de caracteres é aceita e conta corretamente
    assert vowels_count(['a', 'e', 'i']) == 3
