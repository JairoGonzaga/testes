import pytest
from alvo import sort_numbers


# R1 — Ordenação crescente de palavras numéricas de 'zero' a 'nine'

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_todos_os_digitos_em_ordem_reversa():
    assert sort_numbers('nine eight seven six five four three two one zero') == \
        'zero one two three four five six seven eight nine'


def test_r1_todos_os_digitos_ja_ordenados():
    assert sort_numbers('zero one two three four five six seven eight nine') == \
        'zero one two three four five six seven eight nine'


def test_r1_um_unico_elemento():
    assert sort_numbers('five') == 'five'


def test_r1_zero_como_menor_valor():
    assert sort_numbers('one zero') == 'zero one'


def test_r1_nine_como_maior_valor():
    assert sort_numbers('nine one') == 'one nine'


def test_r1_elementos_repetidos_sao_mantidos():
    assert sort_numbers('two one two one') == 'one one two two'


def test_r1_palavras_iguais_consecutivas():
    assert sort_numbers('eight eight eight') == 'eight eight eight'


def test_r1_ordenacao_estavel_para_valores_iguais():
    # sorted() é estável: elementos de mesmo valor mantêm a ordem relativa
    assert sort_numbers('four four four') == 'four four four'


# R1 — Entrada vazia e separadores

def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_espacos_retorna_string_vazia():
    assert sort_numbers('   ') == ''


def test_r1_espacos_multiplos_entre_palavras_sao_ignorados():
    assert sort_numbers('three   one    five') == 'one three five'


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert sort_numbers('  three one five  ') == 'one three five'


def test_r1_um_espaco_no_inicio():
    assert sort_numbers(' two one') == 'one two'


def test_r1_um_espaco_no_fim():
    assert sort_numbers('two one ') == 'one two'


# R1 — Palavras fora do vocabulário (o código não as trata: KeyError)

def test_r1_palavra_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_digito_numerico_nao_suportado_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('1 2 3')


def test_r1_maiuscula_nao_suportada_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three One Five')


def test_r1_palavra_invalida_misturada_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('one two xyz')


# R1 — Separadores que não são espaço (tabulação/quebra de linha tornam o token inválido)

def test_r1_tabulacao_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three\tone')


def test_r1_quebra_de_linha_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three\none')
