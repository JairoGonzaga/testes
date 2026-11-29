import pytest
from alvo import sort_numbers


# R1: entrada é string delimitada por espaço com numerais de 'zero' a 'nine';
# saída é a mesma string ordenada do menor para o maior.


def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordenacao_completa_de_zero_a_nine():
    assert sort_numbers('nine eight seven six five four three two one zero') == \
        'zero one two three four five six seven eight nine'


def test_r1_ja_ordenada_permanece_igual():
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_r1_entrada_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_espacos_retorna_string_vazia():
    assert sort_numbers('   ') == ''


def test_r1_um_unico_elemento_zero():
    assert sort_numbers('zero') == 'zero'


def test_r1_um_unico_elemento_nine():
    assert sort_numbers('nine') == 'nine'


def test_r1_limite_inferior_zero_menor_que_one():
    assert sort_numbers('one zero') == 'zero one'


def test_r1_limite_superior_eight_menor_que_nine():
    assert sort_numbers('nine eight') == 'eight nine'


def test_r1_elementos_repetidos_sao_mantidos():
    assert sort_numbers('two one two one') == 'one one two two'


def test_r1_todos_iguais_sao_mantidos():
    assert sort_numbers('five five five') == 'five five five'


def test_r1_espacos_extras_sao_ignorados():
    assert sort_numbers('  three   one  five ') == 'one three five'


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert sort_numbers(' nine zero ') == 'zero nine'


def test_r1_separador_apenas_espaco_simples_com_multiplos_tokens():
    assert sort_numbers('eight seven') == 'seven eight'


def test_r1_palavra_invalida_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten one')


def test_r1_palavra_com_maiuscula_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three one')


def test_r1_separador_tab_nao_e_tratado_como_espaco():
    with pytest.raises(KeyError):
        sort_numbers('three\tone')


def test_r1_ordenacao_nao_lexicografica_eight_antes_de_nine_e_five_antes_de_seven():
    # Ordenação lexicográfica daria 'eight five four nine one seven six three two zero';
    # o código ordena pelo valor numérico.
    assert sort_numbers('seven five nine four') == 'four five seven nine'


# ---- testes adicionais (rodada 1) ----
# Nenhum teste adicional: a mutação 'nine': 9 -> 10 é equivalente ao original
# para todas as entradas (a função só expõe a ordem relativa dos valores,
# e 'nine' continua sendo o maior valor em ambos os casos).


# ---- testes adicionais (rodada 2) ----
# Nenhum teste novo: a mutação 'nine': 9 -> 10 é equivalente ao original.
# A saída da função depende apenas da ordem relativa dos valores, e 'nine'
# permanece o maior valor nas duas versões, então nenhuma entrada a distingue.
