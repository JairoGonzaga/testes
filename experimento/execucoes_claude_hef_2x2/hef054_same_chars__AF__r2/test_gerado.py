import pytest
from alvo import same_chars


# R1 — Comportamento descrito na docstring: dois textos têm os mesmos caracteres
# (conjunto de caracteres distintos iguais), independentemente de multiplicidade/ordem.

@pytest.mark.parametrize(
    "s0, s1",
    [
        ("eabcdzzzz", "dddzzzzzzzddeddabc"),
    ],
)
def test_r1_exemplo_docstring_true_caracteres_extras_em_ambos(s0, s1):
    # Exemplo da docstring: mesmo conjunto {a,b,c,d,e,z} em ambos os lados.
    assert same_chars(s0, s1) is True


def test_r1_exemplo_docstring_true_s1_contem_todos_s0_repetido():
    # Exemplo da docstring: 'abcd' tem os mesmos caracteres que 'dddddddabc'.
    assert same_chars("abcd", "dddddddabc") is True


def test_r1_exemplo_docstring_true_simetrico():
    # Exemplo da docstring: a comparação é simétrica.
    assert same_chars("dddddddabc", "abcd") is True


def test_r1_exemplo_docstring_false_s0_tem_caractere_extra():
    # Exemplo da docstring: 'e' existe em s0 e não em s1.
    assert same_chars("eabcd", "dddddddabc") is False


def test_r1_exemplo_docstring_false_s1_tem_caractere_extra():
    # Exemplo da docstring: 'e' existe em s1 e não em s0.
    assert same_chars("abcd", "dddddddabce") is False


def test_r1_exemplo_docstring_false_conjuntos_diferentes_com_repeticoes():
    # Exemplo da docstring: s1 não contém 'e', presente em s0.
    assert same_chars("eabcdzzzz", "dddzzzzzzzddddabc") is False


# R1 — Casos-limite (fronteiras) derivados da regra de "mesmos caracteres".

def test_r1_ambas_strings_vazias_sao_iguais():
    # Conjuntos vazios são iguais.
    assert same_chars("", "") is True


def test_r1_uma_vazia_e_outra_nao_vazia_sao_diferentes():
    # Conjunto vazio != conjunto não vazio.
    assert same_chars("", "a") is False
    assert same_chars("a", "") is False


def test_r1_caractere_unico_iguais():
    assert same_chars("a", "a") is True


def test_r1_caractere_unico_diferentes():
    assert same_chars("a", "b") is False


def test_r1_mesmo_caractere_multiplicidade_diferente_sao_iguais():
    # Apenas a presença dos caracteres importa, não a quantidade.
    assert same_chars("aaaa", "a") is True
    assert same_chars("a", "aaaa") is True


def test_r1_identicas_sao_iguais():
    assert same_chars("abcxyz", "abcxyz") is True


def test_r1_mesmos_caracteres_em_ordem_diferente_sao_iguais():
    assert same_chars("abc", "cba") is True


def test_r1_diferenca_de_caso_torna_diferentes():
    # Caracteres 'a' e 'A' são caracteres distintos.
    assert same_chars("abc", "ABC") is False
