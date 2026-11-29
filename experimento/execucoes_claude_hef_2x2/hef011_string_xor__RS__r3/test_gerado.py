import pytest
from alvo import string_xor


# ---------------------------------------------------------------------------
# R1 — XOR binário bit a bit sobre duas strings de '0' e '1', retorno em string
# ---------------------------------------------------------------------------


def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert string_xor('010', '110') == '100'


def test_r1_ambos_zeros_produz_zero():
    # Ramo if i == j -> '0' (par 0,0)
    assert string_xor('0', '0') == '0'


def test_r1_ambos_uns_produz_zero():
    # Ramo if i == j -> '0' (par 1,1)
    assert string_xor('1', '1') == '0'


def test_r1_zero_e_um_produz_um():
    # Ramo else -> '1' (par 0,1)
    assert string_xor('0', '1') == '1'


def test_r1_um_e_zero_produz_um():
    # Ramo else -> '1' (par 1,0)
    assert string_xor('1', '0') == '1'


def test_r1_tabela_verdade_completa_bit_a_bit():
    # Cobre os quatro pares possíveis (00, 01, 10, 11) em uma única chamada
    assert string_xor('0011', '0101') == '0110'


def test_r1_strings_identicas_produzem_todos_zeros():
    assert string_xor('10101', '10101') == '00000'


def test_r1_strings_complementares_produzem_todos_uns():
    assert string_xor('10101', '01010') == '11111'


def test_r1_resultado_preserva_comprimento_das_entradas():
    # Strings de mesmo comprimento: saída tem o mesmo comprimento
    a, b = '1100101', '0011010'
    assert len(string_xor(a, b)) == len(a) == len(b)


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(string_xor('01', '10'), str)


# ---------------------------------------------------------------------------
# R1 — Valores-limite do laço (zip): comprimentos e strings vazias
# ---------------------------------------------------------------------------


def test_r1_limite_strings_vazias_retornam_vazio():
    # Laço executa zero vezes
    assert string_xor('', '') == ''


def test_r1_limite_um_caractere_cada_lado():
    # Menor caso não vazio
    assert string_xor('1', '1') == '0'
    assert string_xor('0', '0') == '0'


def test_r1_limite_a_vazio_b_nao_vazio_retorna_vazio():
    # zip trunca no menor comprimento -> zero iterações
    assert string_xor('', '101') == ''


def test_r1_limite_b_vazio_a_nao_vazio_retorna_vazio():
    assert string_xor('101', '') == ''


def test_r1_limite_a_menor_que_b_trunca_no_menor():
    # zip usa somente os primeiros len(a) caracteres de b
    assert string_xor('10', '1101') == '11'


def test_r1_limite_b_menor_que_a_trunca_no_menor():
    # zip usa somente os primeiros len(b) caracteres de a
    assert string_xor('1101', '10') == '11'


def test_r1_limite_comprimento_um_vs_comprimento_longo():
    assert string_xor('1', '10110') == '1'


def test_r1_limite_comprimento_longo_vs_um():
    assert string_xor('10110', '1') == '1'


# ---------------------------------------------------------------------------
# R1 — Entradas fora do domínio ('0'/'1'): comportamento atual do código
# ---------------------------------------------------------------------------


def test_r1_entrada_invalida_caractere_diferente_de_zero_um_tratado_como_um():
    # Código: qualquer valor diferente de i == j vira '1'
    # 'x' vs '0' -> diferentes -> '1'
    assert string_xor('x', '0') == '1'


def test_r1_entrada_invalida_mesmo_caractere_nao_binario_produz_zero():
    # 'x' vs 'x' -> iguais -> '0'
    assert string_xor('x', 'x') == '0'


def test_r1_entrada_invalida_digito_dois_contra_zero_produz_um():
    # '2' vs '0' -> diferentes -> '1'
    assert string_xor('2', '0') == '1'


def test_r1_entrada_invalida_espaco_contra_zero_produz_um():
    assert string_xor(' ', '0') == '1'


def test_r1_entrada_invalida_caractere_unicode_igual_produz_zero():
    assert string_xor('é', 'é') == '0'


def test_r1_entrada_invalida_caractere_unicode_diferente_produz_um():
    assert string_xor('é', 'ñ') == '1'


# ---------------------------------------------------------------------------
# R1 — Propriedades algébricas do XOR (fixam o comportamento atual)
# ---------------------------------------------------------------------------


def test_r1_propriedade_comutativa():
    a, b = '110010', '011101'
    assert string_xor(a, b) == string_xor(b, a)


def test_r1_propriedade_auto_inversa_produz_zeros():
    a = '110010'
    assert string_xor(a, a) == '000000'


def test_r1_propriedade_xor_com_zeros_preserva_entrada():
    a = '110010'
    assert string_xor(a, '000000') == a


def test_r1_propriedade_xor_com_uns_inverte_entrada():
    a = '110010'
    assert string_xor(a, '111111') == '001101'
