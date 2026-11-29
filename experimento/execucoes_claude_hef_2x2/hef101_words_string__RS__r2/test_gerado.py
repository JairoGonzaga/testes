import pytest
from alvo import words_string


# R1 — Separação de palavras por vírgulas ou espaços (exemplos da docstring)

def test_r1_exemplo_docstring_hi_my_name_is_john():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_one_to_six():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six",
    ]


# R1 — Caminho if not s: entrada vazia retorna lista vazia

def test_r1_entrada_vazia_retorna_lista_vazia():
    assert words_string("") == []


def test_r1_entrada_none_retorna_lista_vazia():
    assert words_string(None) == []


# R1 — Caminho else (letter != ','): caracteres são preservados

def test_r1_palavra_unica_sem_separadores():
    assert words_string("hello") == ["hello"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert words_string("   ") == []


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert words_string(",,,") == []


def test_r1_apenas_virgula_unica_retorna_lista_vazia():
    assert words_string(",") == []


# R1 — Caminho if letter == ',': vírgula vira espaço e é separador

def test_r1_virgula_sem_espaco_separa_palavras():
    assert words_string("a,b,c") == ["a", "b", "c"]


def test_r1_virgula_com_espaco_separa_palavras():
    assert words_string("a, b, c") == ["a", "b", "c"]


def test_r1_virgulas_consecutivas_nao_geram_palavras_vazias():
    assert words_string("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim_ignorada():
    assert words_string(",a,b,") == ["a", "b"]


# R1 — split() sem argumento: espaços múltiplos, tabs e quebras de linha

def test_r1_espacos_multiplos_entre_palavras():
    assert words_string("a    b") == ["a", "b"]


def test_r1_espacos_no_inicio_e_fim_ignorados():
    assert words_string("   a b   ") == ["a", "b"]


def test_r1_tabulacao_e_quebra_de_linha_sao_separadores():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_r1_virgula_seguida_de_espaco_multiplo():
    assert words_string("a,   b") == ["a", "b"]


# R1 — Preservação de caracteres não separadores (letras, dígitos, símbolos)

def test_r1_preserva_maiusculas_e_minusculas():
    assert words_string("Hi MY name") == ["Hi", "MY", "name"]


def test_r1_preserva_digitos_e_simbolos():
    assert words_string("abc123, x-y_z!") == ["abc123", "x-y_z!"]


def test_r1_preserva_acentos_unicode():
    assert words_string("ação, café") == ["ação", "café"]


def test_r1_ponto_nao_e_separador():
    assert words_string("a.b, c") == ["a.b", "c"]


# R1 — Tipo de retorno

def test_r1_retorno_e_lista():
    resultado = words_string("a, b")
    assert isinstance(resultado, list)


def test_r1_retorno_contem_strings():
    resultado = words_string("a, b")
    assert all(isinstance(p, str) for p in resultado)


# R1 — Entradas inválidas (tipos não-string)

def test_r1_entrada_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        words_string(123)


def test_r1_entrada_lista_levanta_type_error_no_join():
    # Lista de strings passa pelo laço e o join funciona, mas
    # letras de elementos não-caractere geram erro na concatenação.
    with pytest.raises(TypeError):
        words_string(["a", "b"])


def test_r1_entrada_bytes_levanta_type_error():
    with pytest.raises(TypeError):
        words_string(b"a b")


# R1 — Valores-limite: string de um único caractere

def test_r1_um_caractere_letra():
    assert words_string("a") == ["a"]


def test_r1_um_caractere_espaco():
    assert words_string(" ") == []


def test_r1_um_caractere_virgula():
    assert words_string(",") == []
