import pytest
from alvo import sort_numbers


# R1 — Ordenação crescente de números por extenso ('zero' a 'nine')

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordenacao_completa_de_zero_a_nove():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_ja_ordenado_permanece_igual():
    assert sort_numbers('zero one two') == 'zero one two'


def test_r1_ordem_invertida_de_dois_elementos():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_elementos_repetidos_sao_mantidos():
    assert sort_numbers('two zero two one') == 'zero one two two'


def test_r1_valor_unico():
    assert sort_numbers('seven') == 'seven'


def test_r1_limite_menor_valor_zero_primeiro():
    assert sort_numbers('one zero') == 'zero one'


def test_r1_limite_maior_valor_nine_por_ultimo():
    assert sort_numbers('nine one') == 'one nine'


def test_r1_todos_os_valores_iguais():
    assert sort_numbers('four four four') == 'four four four'


# R1 — Entradas vazias e espaços (caminho do filtro `if x`)

def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_um_espaco_retorna_string_vazia():
    assert sort_numbers(' ') == ''


def test_r1_apenas_multiplos_espacos_retorna_string_vazia():
    assert sort_numbers('     ') == ''


def test_r1_espacos_extras_entre_palavras_sao_ignorados():
    assert sort_numbers('three  one   five') == 'one three five'


def test_r1_espaco_no_inicio_e_no_fim_sao_ignorados():
    assert sort_numbers('  three one five  ') == 'one three five'


def test_r1_espaco_inicial_com_um_unico_elemento():
    assert sort_numbers(' five ') == 'five'


# R1 — Entradas inválidas (código atual levanta KeyError ao consultar value_map)

def test_r1_palavra_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_digito_numerico_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('1 two')


def test_r1_maiusculas_levantam_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three One')


def test_r1_palavra_invalida_isolada_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('eleven')


# R1 — Separador: somente espaço é delimitador (tabs e vírgulas não separam)

def test_r1_tab_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three\tone')


def test_r1_virgula_nao_e_separador_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three,one')


# R1 — Tipo de retorno

def test_r1_retorno_e_do_tipo_str():
    assert isinstance(sort_numbers('two one'), str)


def test_r1_retorno_vazio_e_do_tipo_str():
    assert isinstance(sort_numbers(''), str)
