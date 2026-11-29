import pytest
from alvo import anti_shuffle


# ---------------------------------------------------------------------------
# R1 — Ordena os caracteres de cada palavra (separada por espaço) por valor ASCII,
#      preservando a ordem das palavras e os espaços em branco.
# ---------------------------------------------------------------------------

# Exemplos canônicos da docstring
def test_r1_exemplo_palavra_unica_ja_ordenada():
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_exemplo_palavra_unica_desordenada():
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_exemplo_frase_com_pontuacao():
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


# Caminho: string vazia (split(' ') produz [''] -> sorted('') -> '')
def test_r1_string_vazia_retorna_vazia():
    assert anti_shuffle('') == ''


# Caminho: apenas um espaço (split produz ['', ''])
def test_r1_apenas_um_espaco_preservado():
    assert anti_shuffle(' ') == ' '


# Caminho: apenas múltiplos espaços — espaços consecutivos são preservados
def test_r1_apenas_espacos_multiplos_preservados():
    assert anti_shuffle('   ') == '   '


# Espaço à esquerda: a string vazia inicial é mantida no lugar
def test_r1_espaco_inicial_preservado():
    assert anti_shuffle(' abc') == ' abc'


def test_r1_espaco_inicial_com_palavra_desordenada():
    assert anti_shuffle(' cba') == ' abc'


# Espaço à direita: a string vazia final é mantida no lugar
def test_r1_espaco_final_preservado():
    assert anti_shuffle('abc ') == 'abc '


def test_r1_espaco_final_com_palavra_desordenada():
    assert anti_shuffle('cba ') == 'abc '


# Espaços consecutivos no meio da frase
def test_r1_espacos_consecutivos_no_meio_preservados():
    assert anti_shuffle('cba  fed') == 'abc  def'


def test_r1_tres_espacos_no_meio_preservados():
    assert anti_shuffle('dcb   gfe') == 'bcd   efg'


# Ordenação ASCII: maiúsculas (65-90) vêm antes de minúsculas (97-122)
def test_r1_maiusculas_antes_de_minusculas_ascii():
    assert anti_shuffle('aA') == 'Aa'


def test_r1_ordenacao_ascii_maiuscula_vs_minuscula_mesma_letra():
    assert anti_shuffle('zZ') == 'Zz'


def test_r1_ordenacao_ascii_todas_maiusculas():
    assert anti_shuffle('CBA') == 'ABC'


def test_r1_ordenacao_ascii_todas_minusculas():
    assert anti_shuffle('cba') == 'abc'


# Dígitos (48-57) vêm antes de letras maiúsculas (65-90)
def test_r1_digitos_antes_de_letras_ascii():
    assert anti_shuffle('a1') == '1a'


def test_r1_digitos_antes_de_maiusculas_ascii():
    assert anti_shuffle('A1') == '1A'


def test_r1_ordem_digitos_ascii():
    assert anti_shuffle('321') == '123'


# Pontuação: caracteres especiais ordenados pelo código ASCII
def test_r1_pontuacao_ordenada_por_ascii():
    # '!' (33) < '#' (35) < '$' (36) < '%' (37)
    assert anti_shuffle('%$#!') == '!#$%'




# Palavra com caracteres repetidos
def test_r1_caracteres_repetidos_ordenados():
    assert anti_shuffle('banana') == 'aaabnn'


def test_r1_todos_caracteres_iguais():
    assert anti_shuffle('aaaa') == 'aaaa'


# Palavra com um único caractere
def test_r1_um_caractere_sem_alteracao():
    assert anti_shuffle('a') == 'a'


# Palavras múltiplas, cada uma ordenada independentemente
def test_r1_multiplas_palavras_ordenadas_independentemente():
    assert anti_shuffle('dcba hgfe') == 'abcd efgh'


def test_r1_ordem_das_palavras_preservada():
    # Palavra 'zz' vem antes de 'aa' na entrada e deve continuar antes na saída
    assert anti_shuffle('zz aa') == 'zz aa'


# Caractere não ASCII (Unicode) — ordenado pelo ponto de código
def test_r1_caractere_acentuado_ordenado_por_codigo():
    # 'a' (97) < 'é' (233) < 'z' (122)? Não: 'z'(122) < 'é'(233)
    assert anti_shuffle('éz') == 'zé'




# Tabulação e quebra de linha NÃO são separadores para o código (só ' ' é)
def test_r1_tabulacao_nao_separa_palavras():
    # '\t' (9) < 'a' (97): todo o bloco é tratado como uma única "palavra"
    assert anti_shuffle('b\ta') == '\tab'


def test_r1_quebra_de_linha_nao_separa_palavras():
    # '\n' (10) < 'a' (97)
    assert anti_shuffle('b\na') == '\nab'


# Entradas inválidas: o código chama s.split(' '), então não-strings falham
def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(['abc'])


def test_r1_entrada_bytes_levanta_type_error():
    # bytes.split(' ') com str argumento levanta TypeError
    with pytest.raises(TypeError):
        anti_shuffle(b'abc')
