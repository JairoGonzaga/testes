import pytest

from alvo import fib4


# Valores de referência calculados a partir do comportamento atual do código.
# Sequência: 0, 0, 2, 0, 2, 4, 8, 14, 26, 48, 88, 162, 298, 548, 1008, 1854, ...


# ---------------------------------------------------------------------------
# R1 - Casos base (n < 4): retorno direto da lista inicial [0, 0, 2, 0]
# ---------------------------------------------------------------------------

def test_r1_caso_base_n0_retorna_0():
    assert fib4(0) == 0


def test_r1_caso_base_n1_retorna_0():
    assert fib4(1) == 0


def test_r1_caso_base_n2_retorna_2():
    assert fib4(2) == 2


def test_r1_caso_base_n3_retorna_0():
    assert fib4(3) == 0


# ---------------------------------------------------------------------------
# R1 - Valores-limite do if n < 4 (último valor do ramo base e primeiro
#      valor do laço)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_do_ramo_base_n3_usa_results_indexado():
    # n = 3 é o último valor de "n < 4" -> indexação direta
    assert fib4(3) == 0


def test_r1_limite_primeiro_valor_do_laco_n4_retorna_2():
    # n = 4 é o primeiro valor que entra no laço (n < 4 é falso)
    assert fib4(4) == 2


# ---------------------------------------------------------------------------
# R1 - Recorrência via laço (n >= 4): fib4(n) = soma dos 4 anteriores
# ---------------------------------------------------------------------------

def test_r1_recorrencia_n4_soma_dos_anteriores():
    # fib4(4) = fib4(3) + fib4(2) + fib4(1) + fib4(0) = 0 + 2 + 0 + 0
    assert fib4(4) == 2


def test_r1_recorrencia_exemplo_docstring_n5_retorna_4():
    assert fib4(5) == 4


def test_r1_recorrencia_exemplo_docstring_n6_retorna_8():
    assert fib4(6) == 8


def test_r1_recorrencia_exemplo_docstring_n7_retorna_14():
    assert fib4(7) == 14


def test_r1_recorrencia_n8_retorna_26():
    assert fib4(8) == 26


def test_r1_recorrencia_n9_retorna_48():
    assert fib4(9) == 48


def test_r1_recorrencia_n10_retorna_88():
    assert fib4(10) == 88


def test_r1_recorrencia_n11_retorna_162():
    assert fib4(11) == 162


def test_r1_recorrencia_n12_retorna_298():
    assert fib4(12) == 298


def test_r1_recorrencia_n13_retorna_548():
    assert fib4(13) == 548


def test_r1_recorrencia_n14_retorna_1008():
    assert fib4(14) == 1008


def test_r1_recorrencia_n15_retorna_1854():
    assert fib4(15) == 1854


def test_r1_recorrencia_valor_grande_n20():
    # Garante que a janela deslizante continua correta com n maior
    esperado = 0
    seq = [0, 0, 2, 0]
    for _ in range(4, 21):
        seq.append(seq[-1] + seq[-2] + seq[-3] + seq[-4])
    esperado = seq[-1]
    assert fib4(20) == esperado


def test_r1_recorrencia_consistente_entre_chamadas_sucessivas():
    # Chamadas repetidas com o mesmo n devem retornar o mesmo resultado
    assert fib4(10) == fib4(10) == 88


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno: inteiro
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5, 10, 20])
def test_r1_tipo_retorno_e_int(n):
    assert isinstance(fib4(n), int)


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora do domínio
#      Código atual: n negativo -> results[n] com índice negativo funciona
#      para -1..-4 (Python indexa do fim) e levanta IndexError para n <= -5.
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_n_menos1_retorna_ultimo_elemento_da_lista_base():
    # results[-1] == 0
    assert fib4(-1) == 0


def test_r1_entrada_negativa_n_menos2_indexacao_python():
    # results[-2] == 2
    assert fib4(-2) == 2


def test_r1_entrada_negativa_n_menos3_indexacao_python():
    # results[-3] == 0
    assert fib4(-3) == 0


def test_r1_entrada_negativa_n_menos4_indexacao_python():
    # results[-4] == 0
    assert fib4(-4) == 0


def test_r1_entrada_negativa_menor_que_menos4_levanta_indexerror():
    # results[-5] está fora da lista de 4 elementos
    with pytest.raises(IndexError):
        fib4(-5)


def test_r1_entrada_negativa_grande_levanta_indexerror():
    with pytest.raises(IndexError):
        fib4(-100)
