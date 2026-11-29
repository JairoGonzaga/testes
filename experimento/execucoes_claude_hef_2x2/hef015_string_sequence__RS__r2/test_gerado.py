import pytest

from alvo import string_sequence


# R1 - Retorna uma string com os números de 0 até n (inclusive), separados por espaço.


def test_r1_exemplo_docstring_zero():
    # Exemplo literal da docstring: string_sequence(0) -> '0'
    assert string_sequence(0) == '0'


def test_r1_exemplo_docstring_cinco():
    # Exemplo literal da docstring: string_sequence(5) -> '0 1 2 3 4 5'
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_n_um_produz_dois_elementos():
    # Limite inferior não trivial: 0 e 1 inclusive
    assert string_sequence(1) == '0 1'


def test_r1_n_dois_produz_tres_elementos():
    assert string_sequence(2) == '0 1 2'


def test_r1_n_dez_inclui_limite_superior():
    # Verifica que o limite superior n é incluído
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_r1_sem_espaco_no_inicio_ou_fim():
    resultado = string_sequence(4)
    assert not resultado.startswith(' ')
    assert not resultado.endswith(' ')


def test_r1_separador_unico_entre_numeros():
    # Separador é exatamente um espaço simples
    resultado = string_sequence(3)
    assert resultado == '0 1 2 3'
    assert '  ' not in resultado


def test_r1_quantidade_de_elementos_igual_a_n_mais_um():
    for n in range(0, 15):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_retorna_tipo_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(7), str)


def test_r1_sequencia_crescente_e_contigua():
    for n in range(0, 12):
        valores = [int(x) for x in string_sequence(n).split(' ')]
        assert valores == list(range(n + 1))


def test_r1_nao_inclui_n_mais_um():
    # Limite superior exclusivo do range interno não deve vazar
    assert string_sequence(5).split(' ')[-1] == '5'


def test_r1_numeros_com_mais_de_um_digito_sem_zero_a_esquerda():
    # Garante representação decimal padrão (ex.: '10', não '010')
    resultado = string_sequence(12)
    assert resultado.split(' ')[-3:] == ['10', '11', '12']


def test_r1_entrada_negativa_retorna_apenas_zero():
    # Comportamento atual para n < 0: range(n + 1) é vazio para n = -1,
    # e para n < -1 também; a saída é a string vazia.
    assert string_sequence(-1) == ''


@pytest.mark.parametrize("n", [-2, -5, -100])
def test_r1_entrada_negativa_menor_que_menos_um_retorna_vazio(n):
    assert string_sequence(n) == ''


def test_r1_entrada_tipo_invalido_levanta_erro():
    # Valor não inteiro: range() levanta TypeError ao receber float via n + 1
    with pytest.raises(TypeError):
        string_sequence(2.5)


def test_r1_entrada_none_levanta_erro():
    with pytest.raises(TypeError):
        string_sequence(None)


def test_r1_entrada_string_levanta_erro():
    with pytest.raises(TypeError):
        string_sequence("5")
