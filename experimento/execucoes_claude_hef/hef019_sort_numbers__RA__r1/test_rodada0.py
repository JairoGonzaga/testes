import pytest
from alvo import sort_numbers


# ---------------------------------------------------------------------------
# R1 - Entrada é string delimitada por espaço com números por extenso
#      (zero..nine); retorna a string ordenada do menor para o maior.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert sort_numbers('three one five') == 'one three five'


def test_r1_string_vazia_retorna_string_vazia():
    # Caminho: lista filtrada vazia -> join produz ''
    assert sort_numbers('') == ''


def test_r1_apenas_espacos_retorna_string_vazia():
    # Caminho: split gera apenas tokens vazios, filtrados pelo "if x"
    assert sort_numbers('   ') == ''


def test_r1_token_unico():
    assert sort_numbers('five') == 'five'


def test_r1_token_unico_zero_limite_inferior():
    assert sort_numbers('zero') == 'zero'


def test_r1_token_unico_nine_limite_superior():
    assert sort_numbers('nine') == 'nine'


def test_r1_todos_os_digitos_em_ordem_crescente_ja_ordenada():
    entrada = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_todos_os_digitos_em_ordem_decrescente():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_todos_os_digitos_embaralhados():
    entrada = 'five zero nine two seven one eight four six three'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_limites_zero_e_nine_extremos_da_faixa():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_limites_zero_e_nine_com_meio_no_meio():
    assert sort_numbers('nine five zero') == 'zero five nine'


def test_r1_valores_duplicados_sao_mantidos():
    assert sort_numbers('two one two one') == 'one one two two'


def test_r1_todos_iguais_mantidos():
    assert sort_numbers('four four four') == 'four four four'


def test_r1_ordenacao_estavel_para_iguais():
    # sorted é estável; tokens iguais mantêm a ordem relativa (indistinguível
    # por valor, mas garante saída de mesmo conteúdo)
    assert sort_numbers('eight zero eight') == 'zero eight eight'


# ---------------------------------------------------------------------------
# R1 (variações de separador) - split(' ') só considera espaço simples.
# O código filtra tokens vazios, então espaços múltiplos são tolerados.
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_tokens_sao_tolerados():
    assert sort_numbers('three   one    five') == 'one three five'


def test_r1_espaco_inicial_e_final_sao_ignorados():
    assert sort_numbers('  three one  ') == 'one three'


def test_r1_espaco_inicial_e_final_com_um_unico_token():
    assert sort_numbers(' two ') == 'two'


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) - palavras fora do mapa causam KeyError no código
# atual (comportamento observado e fixado).
# ---------------------------------------------------------------------------

def test_r1_palavra_invalida_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('three ten five')


def test_r1_token_em_maiusculas_levanta_keyerror():
    # O mapa é case-sensitive
    with pytest.raises(KeyError):
        sort_numbers('Three One')


def test_r1_digito_numerico_levanta_keyerror():
    # Apenas representação por extenso é aceita
    with pytest.raises(KeyError):
        sort_numbers('3 1 5')


def test_r1_token_unico_invalido_levanta_keyerror():
    with pytest.raises(KeyError):
        sort_numbers('eleven')


def test_r1_token_parcialmente_valido_levanta_keyerror():
    # "threes" não está no mapa
    with pytest.raises(KeyError):
        sort_numbers('threes one')


def test_r1_tab_nao_e_separador_levanta_keyerror():
    # split(' ') não divide por tab; 'one\ttwo' vira um único token inválido
    with pytest.raises(KeyError):
        sort_numbers('one\ttwo')


def test_r1_entrada_none_levanta_attributeerror():
    # numbers.split falha para None
    with pytest.raises(AttributeError):
        sort_numbers(None)


def test_r1_entrada_nao_string_levanta_attributeerror():
    with pytest.raises(AttributeError):
        sort_numbers(123)
