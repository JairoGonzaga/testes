import pytest
from alvo import anti_shuffle


# R1 — Cada palavra (separada por espaço) é substituída pela mesma palavra
# com os caracteres em ordem crescente de valor ASCII; a ordem das palavras
# e os espaços são preservados.

def test_r1_palavra_unica_ja_ordenada_permanece_igual():
    # Exemplo da docstring: 'Hi' já está em ordem ASCII ('H' < 'i')
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_e_reordenada_por_ascii():
    # Exemplo da docstring: 'hello' -> 'ehllo'
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_frase_com_pontuacao_exemplo_da_docstring():
    # Exemplo da docstring: palavras ordenadas individualmente, pontuação
    # incluída na palavra, e a ordem das palavras/espaços mantida
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordenacao_usa_valor_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97): maiúsculas vêm antes de minúsculas na ordenação ASCII
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordenacao_com_digitos_e_simbolos_por_valor_ascii():
    # '0' (48) < '9' (57) < 'a' (97); '!' (33) < '0' (48)
    assert anti_shuffle('a9!0') == '!09a'


def test_r1_caracteres_repetidos_sao_mantidos_e_ordenados():
    assert anti_shuffle('banana') == 'aaabnn'


# R1 — Preservação de espaços (fronteiras de separação)

def test_r1_espacos_simples_entre_palavras_sao_preservados():
    assert anti_shuffle('hello world') == 'ehllo dlrow'


def test_r1_multiplos_espacos_consecutivos_sao_preservados():
    assert anti_shuffle('hi  there') == 'hi  eehrt'


def test_r1_espacos_no_inicio_e_no_fim_sao_preservados():
    assert anti_shuffle(' hello ') == ' ehllo '


def test_r1_somente_espacos_permanece_igual():
    assert anti_shuffle('   ') == '   '


# R1 — Valores-limite

def test_r1_string_vazia_retorna_string_vazia():
    assert anti_shuffle('') == ''


def test_r1_um_unico_caractere_permanece_igual():
    assert anti_shuffle('a') == 'a'


def test_r1_palavra_ja_em_ordem_crescente_ascii_permanece_igual():
    assert anti_shuffle('abc') == 'abc'


def test_r1_palavra_em_ordem_decrescente_e_totalmente_ordenada():
    assert anti_shuffle('zyx') == 'xyz'


# R1 — Ordem das palavras preservada

def test_r1_ordem_das_palavras_nao_e_alterada():
    # Cada palavra é ordenada internamente, mas a sequência de palavras
    # permanece a mesma
    assert anti_shuffle('zebra apple') == 'abeprz aelpp'


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ('Hi', 'Hi'),
        ('hello', 'ehllo'),
        ('Hello World!!!', 'Hello !!!Wdlor'),
    ],
)
def test_r1_exemplos_da_docstring_parametrizados(entrada, esperado):
    assert anti_shuffle(entrada) == esperado
