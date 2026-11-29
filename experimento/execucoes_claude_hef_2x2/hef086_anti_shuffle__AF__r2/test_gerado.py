import pytest
from alvo import anti_shuffle


# R1 — Cada palavra (separada por espaço) é substituída por uma nova palavra
# com os caracteres em ordem crescente de valor ASCII. A ordem das palavras
# e os espaços em branco são preservados.


def test_r1_exemplo_palavra_unica_ja_ordenada():
    # Exemplo da docstring: 'Hi' já está em ordem ASCII ('H' = 72, 'i' = 105)
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_exemplo_palavra_unica_reordenada():
    # Exemplo da docstring: 'hello' -> 'ehllo'
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_exemplo_frase_com_pontuacao():
    # Exemplo da docstring: 'Hello World!!!' -> 'Hello !!!Wdlor'
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordenacao_por_valor_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97): maiúsculas vêm antes das minúsculas na ordenação ASCII
    assert anti_shuffle('aB') == 'Ba'


def test_r1_caracteres_repetidos_sao_mantidos():
    # Todas as ocorrências devem ser preservadas na palavra reordenada
    assert anti_shuffle('banana') == 'aaabnn'


def test_r1_palavra_com_um_unico_caractere():
    assert anti_shuffle('a') == 'a'


def test_r1_palavra_ja_ordenada_permanece_igual():
    assert anti_shuffle('abc') == 'abc'


def test_r1_palavra_em_ordem_decrescente():
    assert anti_shuffle('cba') == 'abc'


def test_r1_ordem_das_palavras_e_preservada():
    # Cada palavra é ordenada individualmente; a sequência das palavras não muda
    assert anti_shuffle('cab dog') == 'abc dgo'


def test_r1_espacos_em_branco_sao_preservados():
    # Espaços múltiplos entre palavras devem ser mantidos
    assert anti_shuffle('cba   fed') == 'abc   def'


def test_r1_espaco_inicial_e_final_sao_preservados():
    assert anti_shuffle(' cba ') == ' abc '


def test_r1_string_vazia_retorna_string_vazia():
    # Valor-limite: entrada vazia
    assert anti_shuffle('') == ''


def test_r1_apenas_espacos_sao_preservados():
    # Valor-limite: somente espaços em branco
    assert anti_shuffle('   ') == '   '


def test_r1_digitos_sao_ordenados_por_valor_ascii():
    # '0' (48) < '9' (57) < 'a' (97)
    assert anti_shuffle('9a0') == '09a'


def test_r1_pontuacao_e_ordenada_por_valor_ascii():
    # '!' (33) < 'a' (97) < '~' (126)
    assert anti_shuffle('~a!') == '!a~'


def test_r1_palavras_com_tamanhos_diferentes():
    assert anti_shuffle('zy x wvu') == 'yz x uvw'
