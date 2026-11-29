import pytest
from alvo import anti_shuffle


# R1 — Cada palavra (separada por espaço) é substituída por uma nova palavra
#       com os caracteres em ordem crescente de valor ASCII.
#      A ordem das palavras e os espaços em branco são preservados.

def test_r1_palavra_unica_ja_ordenada_permanece_igual():
    # Exemplo da docstring: 'Hi' -> 'Hi' ('H' = 72, 'i' = 105)
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_desordenada_e_ordenada():
    # Exemplo da docstring: 'hello' -> 'ehllo'
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_ordena_por_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97): maiúsculas vêm antes das minúsculas em ASCII
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordena_por_ascii_pontuacao_e_digitos():
    # '!' (33) < '0' (48) < 'A' (65) < 'a' (97)
    assert anti_shuffle('a0A!') == '!0Aa'


def test_r1_multiplas_palavras_mantem_ordem_das_palavras():
    # Exemplo da docstring: 'Hello World!!!' -> 'Hello !!!Wdlor'
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_preserva_espacos_simples_entre_palavras():
    assert anti_shuffle('cba fed') == 'abc def'


def test_r1_preserva_espacos_multiplos_em_branco():
    # Espaços em branco devem ser mantidos exatamente como estão
    assert anti_shuffle('cba   fed') == 'abc   def'


def test_r1_preserva_espaco_inicial_e_final():
    assert anti_shuffle(' cba ') == ' abc '


def test_r1_preserva_ordem_das_palavras_na_frase():
    # A ordem das palavras não deve ser alterada, apenas o conteúdo de cada uma
    assert anti_shuffle('zebra abacaxi') == 'aberz aabcaixo'


# Valores-limite

def test_r1_string_vazia_retorna_string_vazia():
    assert anti_shuffle('') == ''


def test_r1_apenas_espacos_sao_preservados():
    assert anti_shuffle('   ') == '   '


def test_r1_caractere_unico_permanece_igual():
    assert anti_shuffle('a') == 'a'


def test_r1_palavra_com_caracteres_repetidos_e_ordenada():
    # 'banana' -> letras ordenadas por ASCII: a,a,a,b,n,n
    assert anti_shuffle('banana') == 'aaabnn'
