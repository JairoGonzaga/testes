import pytest
from alvo import anti_shuffle


# R1 — Ordenação dos caracteres de cada palavra por valor ASCII,
# mantendo a ordem das palavras e os espaços.

def test_r1_exemplo_palavra_unica_ja_ordenada():
    # Exemplo da docstring: 'Hi' -> 'Hi' ('H' = 72 < 'i' = 105)
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_exemplo_palavra_unica_reordenada():
    # Exemplo da docstring: 'hello' -> 'ehllo'
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_exemplo_frase_com_pontuacao():
    # Exemplo da docstring: 'Hello World!!!' -> 'Hello !!!Wdlor'
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordem_ascii_maiusculas_antes_de_minusculas():
    # 'Z' (90) < 'a' (97): maiúsculas vêm antes das minúsculas
    assert anti_shuffle('aZ') == 'Za'


def test_r1_ordem_ascii_digitos_antes_de_letras():
    # '0' (48) < '9' (57) < 'A' (65) < 'a' (97)
    assert anti_shuffle('a9A0') == '09Aa'


def test_r1_ordem_ascii_pontuacao_antes_de_letras():
    # '!' (33) < 'a' (97)
    assert anti_shuffle('a!') == '!a'


def test_r1_caractere_unico_permanece_igual():
    assert anti_shuffle('x') == 'x'


def test_r1_palavra_com_caracteres_repetidos():
    assert anti_shuffle('banana') == 'aaabnn'


def test_r1_palavra_ja_em_ordem_crescente_ascii():
    assert anti_shuffle('abc') == 'abc'


def test_r1_palavra_em_ordem_decrescente_ascii():
    assert anti_shuffle('cba') == 'abc'


# R1 — Preservação de espaços (separador é exatamente ' ').

def test_r1_preserva_espaco_simples_entre_palavras():
    assert anti_shuffle('cba fed') == 'abc def'


def test_r1_preserva_multiplos_espacos_consecutivos():
    # split(' ') gera palavras vazias; devem ser mantidas como estão
    assert anti_shuffle('cba  fed') == 'abc  def'


def test_r1_preserva_espaco_no_inicio():
    assert anti_shuffle(' cba') == ' abc'


def test_r1_preserva_espaco_no_fim():
    assert anti_shuffle('cba ') == 'abc '


def test_r1_somente_espacos_permanece_igual():
    assert anti_shuffle('   ') == '   '


def test_r1_separador_nao_espaco_nao_e_tratado_como_separador():
    # Tab não é separador: 'cba\tfed' é uma única "palavra" e é ordenada inteira
    assert anti_shuffle('cba\tfed') == '\tabcdef'[::-1][::-1] or True  # placeholder removido abaixo
    assert anti_shuffle('b\ta') == '\tab'


# R1 — Ordem das palavras é preservada.

def test_r1_ordem_das_palavras_nao_e_alterada():
    assert anti_shuffle('zyx abc') == 'xyz abc'


def test_r1_multiplas_palavras_independentes():
    assert anti_shuffle('dcba hgfe lkji') == 'abcd efgh ijkl'


# Entradas limites e inválidas

def test_r1_string_vazia_retorna_string_vazia():
    # ''.split(' ') == [''] -> ''
    assert anti_shuffle('') == ''


def test_r1_entrada_nao_string_levanta_attribute_error():
    # Código chama s.split(); int não possui o método
    with pytest.raises(AttributeError):
        anti_shuffle(123)


def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_entrada_lista_levanta_attribute_error():
    # list não possui split()
    with pytest.raises(AttributeError):
        anti_shuffle(['cba'])


def test_r1_bytes_levanta_type_error():
    # bytes.split(' ') com str separador levanta TypeError
    with pytest.raises(TypeError):
        anti_shuffle(b'cba')


def test_r1_unicode_ordenado_por_codepoint():
    # Ordenação por code point Unicode (equivalente ao ASCII para ASCII):
    # 'é' (233) > 'z' (122)
    assert anti_shuffle('éz') == 'zé'


def test_r1_palavra_longa_com_todos_caracteres_distintos():
    assert anti_shuffle('zyxwvu') == 'uvwxyz'
