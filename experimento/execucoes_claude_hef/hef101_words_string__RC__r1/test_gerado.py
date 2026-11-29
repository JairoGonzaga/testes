import pytest
from alvo import words_string


# R1 — Separação de palavras por vírgulas e/ou espaços (exemplos da docstring)

def test_r1_exemplo_docstring_hi_my_name_is_john():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_one_to_six():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


# Caminho: `if not s:` verdadeiro (entrada vazia / falsy)

def test_r1_string_vazia_retorna_lista_vazia():
    assert words_string("") == []


def test_r1_none_retorna_lista_vazia():
    # `not None` é True, portanto o caminho de retorno antecipado é tomado
    assert words_string(None) == []


# Caminho: `if not s:` falso (entrada truthy) — limite logo acima do falsy

def test_r1_um_caractere_nao_vazio_nao_dispara_retorno_antecipado():
    assert words_string("a") == ["a"]


def test_r1_espaco_unico_e_truthy_mas_resulta_em_lista_vazia():
    # " " é truthy (passa pelo laço), e split() descarta espaços
    assert words_string(" ") == []


# Caminho: laço com `letter == ','` verdadeiro

def test_r1_virgula_isolada_vira_separador():
    assert words_string(",") == []


def test_r1_virgula_entre_palavras_sem_espaco():
    assert words_string("a,b") == ["a", "b"]


def test_r1_multiplas_virgulas_consecutivas():
    assert words_string("a,,b") == ["a", "b"]


def test_r1_virgulas_no_inicio_e_no_fim():
    assert words_string(",a,b,") == ["a", "b"]


# Caminho: laço com `letter == ','` falso (else)

def test_r1_palavra_sem_separadores_retorna_um_elemento():
    assert words_string("palavra") == ["palavra"]


def test_r1_espacos_sao_mantidos_e_tratados_pelo_split():
    assert words_string("a b  c") == ["a", "b", "c"]


def test_r1_caractere_que_nao_e_virgula_nem_espaco_permanece():
    assert words_string("a;b") == ["a;b"]


# Caminho: split() — tratamento de espaços em branco

def test_r1_espacos_no_inicio_e_no_fim_sao_removidos():
    assert words_string("   Hi   ") == ["Hi"]


def test_r1_tabs_e_quebras_de_linha_sao_separadores():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_r1_virgula_e_espaco_combinados():
    assert words_string("a, b ,c") == ["a", "b", "c"]


# Entradas não textuais que não são falsy

def test_r1_entrada_nao_string_truthy_levanta_erro():
    # Iterar sobre um inteiro levanta TypeError no laço `for letter in s`
    with pytest.raises(TypeError):
        words_string(123)
