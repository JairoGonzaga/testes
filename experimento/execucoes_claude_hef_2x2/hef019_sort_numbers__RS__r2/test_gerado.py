import pytest
from alvo import sort_numbers


# R1 — Ordenação de números por extenso do menor para o maior


def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_todos_os_digitos_em_ordem_reversa():
    assert sort_numbers('nine eight seven six five four three two one zero') == \
        'zero one two three four five six seven eight nine'


def test_r1_todos_os_digitos_ja_ordenados():
    assert sort_numbers('zero one two three four five six seven eight nine') == \
        'zero one two three four five six seven eight nine'


def test_r1_um_unico_numero():
    assert sort_numbers('five') == 'five'


def test_r1_dois_numeros_fora_de_ordem():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_dois_numeros_em_ordem():
    assert sort_numbers('zero nine') == 'zero nine'


def test_r1_valores_repetidos_sao_mantidos():
    assert sort_numbers('three one three one') == 'one one three three'


def test_r1_zero_e_nove_extremos():
    assert sort_numbers('nine zero five') == 'zero five nine'


def test_r1_ordenacao_estavel_para_iguais():
    # Elementos iguais preservam a ordem relativa original (sorted é estável)
    assert sort_numbers('two two two') == 'two two two'


# R1 — Entrada vazia e separadores


def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_espaco_retorna_string_vazia():
    assert sort_numbers(' ') == ''


def test_r1_multiplos_espacos_sao_ignorados():
    assert sort_numbers('three   one  five') == 'one three five'


def test_r1_espacos_no_inicio_e_no_fim_sao_removidos():
    assert sort_numbers('  three one five  ') == 'one three five'


def test_r1_espacos_apenas_em_branco_entre_tokens_vazios():
    assert sort_numbers('   nine    zero   ') == 'zero nine'


# R1 — Entradas inválidas (o código lança KeyError para palavras fora do mapa)


def test_r1_palavra_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_digito_numerico_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('3 1 5')


def test_r1_maiusculas_levantam_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three One Five')


def test_r1_separador_tab_nao_e_tratado_como_espaco():
    # O split é feito apenas por ' ', então 'three\tone' vira um único token inválido
    with pytest.raises(KeyError):
        sort_numbers('three\tone')


def test_r1_palavra_parcial_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('thre one')
