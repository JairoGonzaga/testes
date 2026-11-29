import pytest
from alvo import find_max


# R1 — Retorna a palavra com o maior número de caracteres únicos

def test_r1_retorna_palavra_com_mais_caracteres_unicos():
    # "string" tem 6 caracteres únicos; "name" e "of" têm menos
    assert find_max(["name", "of", "string"]) == "string"


def test_r1_palavra_com_mais_caracteres_unicos_mesmo_com_repeticoes():
    # "aaaaaaa" tem 1 caractere único; "bb" e "cc" também têm 1 cada,
    # mas "aaaaaaa" vem primeiro em ordem lexicográfica entre os empatados
    assert find_max(["aaaaaaa", "bb", "cc"]) == "aaaaaaa"


# R1 — Desempate: quando há empate no número de caracteres únicos,
# retorna a palavra que vem primeiro em ordem lexicográfica

def test_r1_desempate_por_ordem_lexicografica():
    # "name", "enam" e "game" têm os mesmos 4 caracteres únicos;
    # "enam" é a primeira em ordem lexicográfica
    assert find_max(["name", "enam", "game"]) == "enam"


def test_r1_desempate_nao_depende_da_ordem_de_entrada():
    # Mesmo conjunto de palavras empatadas, em ordem diferente
    assert find_max(["game", "enam", "name"]) == "enam"


def test_r1_desempate_lexicografico_com_palavras_de_mesmo_tamanho():
    # "abc" e "abd" têm 3 caracteres únicos cada; "abc" é lexicograficamente menor
    assert find_max(["abd", "abc"]) == "abc"


# R1 — Casos de fronteira

def test_r1_lista_com_um_unico_elemento():
    assert find_max(["abc"]) == "abc"


def test_r1_palavra_vazia_nao_e_escolhida_sobre_palavra_nao_vazia():
    # Uma palavra com caracteres únicos sempre supera uma palavra vazia
    assert find_max(["", "a"]) == "a"


def test_r1_todas_as_palavras_sao_iguais():
    assert find_max(["xyz", "xyz", "xyz"]) == "xyz"


def test_r1_palavra_com_todos_caracteres_distintos_vence():
    # "abcd" tem 4 únicos; "aabbccdd" tem 4 únicos também, mas "aabbccdd" é
    # lexicograficamente maior que "abcd"? Comparação: "a"=="a", "a"<"b" -> "aabbccdd" < "abcd"
    # Ambas empatam em 4 caracteres únicos; desempate lexicográfico escolhe "aabbccdd"
    assert find_max(["abcd", "aabbccdd"]) == "aabbccdd"


def test_r1_palavra_maior_com_menos_unicos_perde():
    # "zzzzzzzzzz" tem 1 caractere único; "ab" tem 2 -> "ab" vence
    assert find_max(["zzzzzzzzzz", "ab"]) == "ab"
