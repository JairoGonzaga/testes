import pytest
from alvo import words_string


# R1 — Separação de palavras por vírgulas ou espaços (exemplos da docstring)

def test_r1_exemplo_docstring_hi_my_name_is_john():
    assert words_string("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]


def test_r1_exemplo_docstring_one_two_three_four_five_six():
    assert words_string("One, two, three, four, five, six") == [
        "One", "two", "three", "four", "five", "six"
    ]


# R1 — Caminho: entrada vazia (if not s: return [])

def test_r1_entrada_vazia_retorna_lista_vazia():
    assert words_string("") == []


def test_r1_entrada_none_retorna_lista_vazia():
    assert words_string(None) == []


def test_r1_entrada_apenas_um_caractere_nao_vazio_nao_entra_no_ramo_vazio():
    assert words_string("a") == ["a"]


# R1 — Caminho: vírgula é trocada por espaço (if letter == ',')

def test_r1_virgula_unica_separa_duas_palavras():
    assert words_string("a,b") == ["a", "b"]


def test_r1_virgula_seguida_de_espaco_nao_gera_palavra_vazia():
    assert words_string("a, b") == ["a", "b"]


def test_r1_multiplas_virgulas_consecutivas_nao_geram_palavras_vazias():
    assert words_string("a,,,b") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert words_string(",,,") == []


def test_r1_virgula_no_inicio_e_no_fim_sao_ignoradas():
    assert words_string(",a,b,") == ["a", "b"]


# R1 — Caminho: caracteres diferentes de vírgula são preservados (else)

def test_r1_espacos_simples_separam_palavras():
    assert words_string("one two three") == ["one", "two", "three"]


def test_r1_mistura_virgula_e_espaco():
    assert words_string("x, y z,w") == ["x", "y", "z", "w"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert words_string("     ") == []


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert words_string("   palavra   ") == ["palavra"]


def test_r1_espacos_multiplos_entre_palavras_sao_colapsados():
    assert words_string("a     b") == ["a", "b"]


def test_r1_tabulacao_e_quebra_de_linha_tambem_separam_palavras():
    assert words_string("a\tb\nc") == ["a", "b", "c"]


def test_r1_caracteres_especiais_sao_preservados_dentro_da_palavra():
    assert words_string("ola-mundo! teste?") == ["ola-mundo!", "teste?"]


def test_r1_acentos_e_unicode_sao_preservados():
    assert words_string("ação, coração") == ["ação", "coração"]


def test_r1_ponto_e_virgula_nao_e_separador():
    assert words_string("a;b") == ["a;b"]


def test_r1_palavra_unica_sem_separador():
    assert words_string("Hello") == ["Hello"]


# R1 — Caminho: retorno final (split) e tipo do resultado

def test_r1_retorno_e_sempre_lista():
    assert isinstance(words_string("a b"), list)


def test_r1_retorno_vazio_e_lista_nao_none():
    resultado = words_string("")
    assert resultado is not None
    assert isinstance(resultado, list)


def test_r1_elementos_do_retorno_sao_strings():
    assert all(isinstance(p, str) for p in words_string("a, b c"))


def test_r1_palavras_nao_contem_virgula_nem_espaco():
    resultado = words_string("um, dois  tres,quatro")
    for palavra in resultado:
        assert "," not in palavra
        assert " " not in palavra


def test_r1_ordem_das_palavras_e_preservada():
    assert words_string("c, b, a") == ["c", "b", "a"]


# R1 — Entradas inválidas (tipos não-string)

def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        words_string(123)


def test_r1_lista_levanta_erro_ao_iterar_caracteres_nao_string():
    # for letter in s itera sobre elementos; s_list.append(letter) mistura tipos
    # e "".join falha com TypeError para elementos não-string.
    with pytest.raises(TypeError):
        words_string([1, 2, 3])
