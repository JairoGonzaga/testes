import pytest

from alvo import same_chars


# R1 — Duas palavras têm os mesmos caracteres (conjunto de caracteres distintos),
# independentemente da frequência ou ordem. Exemplos da docstring.

def test_r1_exemplo_docstring_verdadeiro_com_repeticoes_e_extras():
    # 'eabcdzzzz' e 'dddzzzzzzzddeddabc' têm o mesmo conjunto {a,b,c,d,e,z}
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_exemplo_docstring_verdadeiro_repeticoes_em_uma_palavra():
    # Mesmo conjunto {a,b,c,d}, apenas com repetições diferentes
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_exemplo_docstring_verdadeiro_ordem_invertida():
    # A ordem dos argumentos não altera o resultado
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_exemplo_docstring_falso_caractere_extra_em_s0():
    # 'e' existe apenas em s0 -> conjuntos diferentes
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_exemplo_docstring_falso_caractere_extra_em_s1():
    # 'e' existe apenas em s1 -> conjuntos diferentes
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_exemplo_docstring_falso_mesmo_conjunto_mas_z_ausente():
    # s1 contém 'z' e s0 não contém 'z'? Aqui s0 contém z; s1 contém z também,
    # mas o exemplo indica diferença: s1 não tem o 'e'; conjuntos {a,b,c,d,e,z} x {a,b,c,d,z}
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# R1 — Casos de fronteira: strings vazias e caractere único.

def test_r1_fronteira_ambas_vazias_sao_iguais():
    # Dois conjuntos vazios são iguais
    assert same_chars('', '') is True


def test_r1_fronteira_uma_vazia_e_outra_nao_sao_diferentes():
    assert same_chars('', 'a') is False
    assert same_chars('a', '') is False


def test_r1_fronteira_caractere_unico_iguais():
    assert same_chars('a', 'a') is True


def test_r1_fronteira_caractere_unico_diferentes():
    assert same_chars('a', 'b') is False


def test_r1_fronteira_mesmo_caractere_repetido_vs_unico():
    # Frequência não importa: {a} == {a}
    assert same_chars('aaaa', 'a') is True


def test_r1_fronteira_palavra_identica():
    assert same_chars('abc', 'abc') is True


def test_r1_fronteira_anagramas_com_mesmo_conjunto():
    # Ordem não importa
    assert same_chars('abc', 'cba') is True
