import pytest
from alvo import sort_numbers


# R1 — Ordenação crescente de números escritos por extenso (zero a nove)

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordenacao_completa_zero_a_nove():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_ja_ordenada_permanece_igual():
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_r1_palavra_unica():
    assert sort_numbers('five') == 'five'


def test_r1_extremos_zero_e_nove():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_extremos_limites_de_valor_menor_e_maior():
    assert sort_numbers('eight one') == 'one eight'
    assert sort_numbers('one eight') == 'one eight'


def test_r1_palavras_repetidas_sao_mantidas():
    assert sort_numbers('two zero two one zero') == 'zero zero one two two'


def test_r1_todas_iguais():
    assert sort_numbers('four four four') == 'four four four'


def test_r1_ordem_de_ordenacao_por_valor_nao_alfabetica():
    # 'eight' < 'five' < 'four' < 'nine' < 'one' < 'seven' < 'six' < 'three' < 'two' < 'zero'
    # alfabeticamente, mas a ordenação deve ser numérica (zero=0 ... nine=9)
    assert sort_numbers('one two three four five six seven eight nine zero') == \
        'zero one two three four five six seven eight nine'


def test_r1_cada_palavra_valida_individualmente():
    palavras = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
    for palavra in palavras:
        assert sort_numbers(palavra) == palavra


# R1 — Tratamento de separadores e entradas vazias (caminhos do código)

def test_r1_string_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_espacos_retorna_string_vazia():
    assert sort_numbers('   ') == ''


def test_r1_espacos_multiplos_entre_palavras_sao_ignorados():
    assert sort_numbers('three   one    five') == 'one three five'


def test_r1_espaco_no_inicio_e_no_fim_sao_ignorados():
    assert sort_numbers('  three one five  ') == 'one three five'


def test_r1_espaco_inicial_com_uma_palavra():
    assert sort_numbers(' two') == 'two'


def test_r1_espaco_final_com_uma_palavra():
    assert sort_numbers('two ') == 'two'


def test_r1_tabulacao_nao_e_separador_e_gera_erro():
    # split(' ') não divide em tabs; 'two\tone' vira um único token inválido
    with pytest.raises(KeyError):
        sort_numbers('two\tone')


def test_r1_quebra_de_linha_nao_e_separador_e_gera_erro():
    with pytest.raises(KeyError):
        sort_numbers('two\none')


# R1 — Entradas inválidas (palavra fora do conjunto zero..nine)

def test_r1_palavra_desconhecida_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_palavra_com_maiuscula_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('Three one five')


def test_r1_algarismo_em_vez_de_palavra_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('3 one five')


def test_r1_palavra_quase_valida_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('threee one')


def test_r1_entrada_invalida_no_meio_gera_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('one xyz three')


def test_r1_none_gera_attributeerror():
    with pytest.raises(AttributeError):
        sort_numbers(None)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import sort_numbers


# R1 — Detecção de alteração do valor numérico de 'nine' (mutação linha 22: 9 → 10)
# Com 'nine' = 10 o resultado para entradas que misturam 'nine' com palavras de valor 8
# ou com entradas repetidas continua ordenado, mas a comparação com valores acima de 9
# não é verificável por ordem relativa isolada; por isso usamos listas em que a posição
# de 'nine' é determinada pela ordem total de todas as palavras do conjunto.

def test_r1_ordem_total_inclui_nine_como_maior_valor_com_todas_as_palavras():
    entrada = 'nine zero one two three four five six seven eight'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_nine_nao_pode_ficar_antes_de_eight_em_lista_mista_repetida():
    entrada = 'eight nine eight nine eight'
    assert sort_numbers(entrada) == 'eight eight eight nine nine'


def test_r1_nine_com_duas_ocorrencias_fica_depois_de_todas_as_outras_palavras():
    entrada = 'nine seven nine five nine'
    assert sort_numbers(entrada) == 'five seven nine nine nine'


def test_r1_nine_e_maior_que_seis_mesmo_com_listas_repetidas():
    entrada = 'six nine six nine six'
    assert sort_numbers(entrada) == 'six six six nine nine'


def test_r1_nine_entre_eight_e_zero_em_lista_longa():
    entrada = 'zero nine eight zero nine eight zero'
    assert sort_numbers(entrada) == 'zero zero zero eight eight nine nine'


def test_r1_apenas_nine_repetido_retorna_sem_alteracao():
    assert sort_numbers('nine nine nine nine') == 'nine nine nine nine'


def test_r1_nine_com_um_no_inicio_da_lista_e_zero_no_fim():
    assert sort_numbers('nine one') == 'one nine'
