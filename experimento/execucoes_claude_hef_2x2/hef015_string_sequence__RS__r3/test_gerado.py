import pytest

from alvo import string_sequence


# R1 — Retorna números separados por espaço, de 0 até n inclusive.

def test_r1_zero_retorna_apenas_zero():
    # Exemplo da docstring: string_sequence(0) == '0'
    assert string_sequence(0) == '0'


def test_r1_cinco_retorna_sequencia_de_0_a_5():
    # Exemplo da docstring: string_sequence(5) == '0 1 2 3 4 5'
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_um_retorna_zero_e_um():
    # Valor-limite logo acima do zero
    assert string_sequence(1) == '0 1'


def test_r1_dois_retorna_0_1_2():
    assert string_sequence(2) == '0 1 2'


def test_r1_inclui_o_limite_superior_n():
    # n deve estar incluído na saída (limite superior inclusivo)
    resultado = string_sequence(7)
    assert resultado.split(' ')[-1] == '7'


def test_r1_nao_ultrapassa_n():
    # Nenhum valor maior que n deve aparecer
    resultado = string_sequence(7)
    assert '8' not in resultado.split(' ')
    assert resultado.split(' ')[-1] == '7'


def test_r1_quantidade_de_elementos_e_n_mais_um():
    for n in range(0, 20):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_separador_e_um_unico_espaco():
    resultado = string_sequence(4)
    assert resultado == '0 1 2 3 4'
    assert '  ' not in resultado
    assert ',' not in resultado


def test_r1_sem_espacos_nas_bordas():
    resultado = string_sequence(3)
    assert resultado == resultado.strip()


def test_r1_elementos_em_ordem_crescente():
    for n in range(0, 15):
        valores = [int(x) for x in string_sequence(n).split(' ')]
        assert valores == list(range(n + 1))


def test_r1_retorna_tipo_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(10), str)


def test_r1_valor_grande_mantem_formato():
    resultado = string_sequence(100)
    valores = resultado.split(' ')
    assert len(valores) == 101
    assert valores[0] == '0'
    assert valores[-1] == '100'


def test_r1_entrada_negativa_retorna_zero_ou_lista_vazia_como_no_codigo():
    # Comportamento atual: range(n + 1) para n = -1 é vazio, logo a string é ''.
    # Para n <= -2, range(n + 1) também é vazio.
    assert string_sequence(-1) == ''
    assert string_sequence(-5) == ''


def test_r1_entrada_negativa_limite_menos_dois():
    # Valor-limite do lado negativo: n = -2 produz range(-1) vazio -> ''
    assert string_sequence(-2) == ''


def test_r1_entrada_nao_inteira_levanta_erro():
    # range() não aceita float; o comportamento atual é TypeError
    with pytest.raises(TypeError):
        string_sequence(2.5)


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        string_sequence(None)


def test_r1_entrada_string_levanta_erro():
    with pytest.raises(TypeError):
        string_sequence('5')
