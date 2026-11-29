import pytest
from alvo import split_words


# R1 — Se há espaços em branco, divide por espaços em branco.

def test_r1_split_por_espaco_simples():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_split_por_multiplos_espacos_em_branco():
    assert split_words("Hello   world  foo") == ["Hello", "world", "foo"]


def test_r1_split_por_tabulacao_e_quebra_de_linha():
    assert split_words("Hello\tworld\nfoo") == ["Hello", "world", "foo"]


def test_r1_espaco_tem_precedencia_sobre_virgula():
    assert split_words("Hello, world,foo") == ["Hello,", "world,foo"]


# R1 — Se não há espaços em branco, mas há vírgulas, divide por vírgulas.

def test_r1_split_por_virgula_quando_nao_ha_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_split_por_multiplas_virgulas():
    assert split_words("a,b,c,d") == ["a", "b", "c", "d"]


# R1 — Se não há espaços nem vírgulas, retorna a contagem de letras
# minúsculas de ordem ímpar no alfabeto (ord('a') = 0, ..., ord('z') = 25).
# Letras de ordem ímpar: b(1), d(3), f(5), h(7), j(9), l(11), n(13),
# p(15), r(17), t(19), v(21), x(23), z(25).

def test_r1_contagem_letras_ordem_impar_exemplo_da_docstring():
    assert split_words("abcdef") == 3


def test_r1_contagem_zero_quando_nao_ha_letras_impares():
    # 'a', 'c', 'e', 'g' têm ordem par (0, 2, 4, 6)
    assert split_words("aceg") == 0


def test_r1_contagem_todas_as_letras_impares():
    assert split_words("bdfhjlnprtvxz") == 13


def test_r1_contagem_considera_apenas_minusculas():
    # Maiúsculas não são contadas; 'b' e 'd' são minúsculas de ordem ímpar
    assert split_words("BDbd") == 2


def test_r1_contagem_ignora_caracteres_nao_alfabeticos():
    # Sem espaços e sem vírgulas; dígitos e símbolos não são letras minúsculas
    assert split_words("b1d2!f") == 3


@pytest.mark.parametrize("letra, ordem", [
    ("a", 0), ("b", 1), ("c", 2), ("z", 25),
])
def test_r1_fronteira_ordem_das_letras(letra, ordem):
    # Verifica o mapeamento de ordem: letra ímpar conta como 1, par não conta
    expected = 1 if ordem % 2 == 1 else 0
    assert split_words(letra) == expected


# R1 — Fronteiras: texto vazio e entrada sem separadores.

def test_r1_fronteira_string_vazia_retorna_zero():
    assert split_words("") == 0


def test_r1_fronteira_uma_unica_palavra_sem_separadores():
    # Sem espaço nem vírgula, cai na contagem de letras
    assert split_words("z") == 1
