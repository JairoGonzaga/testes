import pytest
from alvo import eat


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_eat_5_6_10():
    assert eat(5, 6, 10) == [11, 4]


def test_r1_exemplo_eat_4_8_9():
    assert eat(4, 8, 9) == [12, 1]


def test_r1_exemplo_eat_1_10_10():
    assert eat(1, 10, 10) == [11, 0]


def test_r1_exemplo_eat_2_11_5():
    assert eat(2, 11, 5) == [7, 0]


# ---------------------------------------------------------------------------
# R1 - Ramo "need <= remaining": total = number + need, sobra = remaining - need
# ---------------------------------------------------------------------------

def test_r1_ramo_suficiente_valores_tipicos():
    assert eat(3, 4, 10) == [7, 6]


def test_r1_ramo_suficiente_need_zero():
    # need = 0 e' valido e nao altera o estoque nem o total
    assert eat(7, 0, 5) == [7, 5]


def test_r1_ramo_suficiente_number_zero():
    assert eat(0, 3, 8) == [3, 5]


def test_r1_ramo_suficiente_todos_zero():
    assert eat(0, 0, 0) == [0, 0]


# ---------------------------------------------------------------------------
# R1 - Ramo "need > remaining": come tudo que resta, sobra 0
# ---------------------------------------------------------------------------

def test_r1_ramo_insuficiente_valores_tipicos():
    assert eat(2, 9, 4) == [6, 0]


def test_r1_ramo_insuficiente_remaining_zero():
    # Sem estoque: nada e' comido, continua com fome
    assert eat(5, 3, 0) == [5, 0]


def test_r1_ramo_insuficiente_number_zero():
    assert eat(0, 10, 4) == [4, 0]


# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparacion need <= remaining
# ---------------------------------------------------------------------------

def test_r1_limite_need_igual_remaining_ramo_suficiente():
    # need == remaining cai no primeiro ramo (<=): sobra exatamente 0
    assert eat(4, 6, 6) == [10, 0]


def test_r1_limite_need_um_menor_que_remaining():
    assert eat(4, 5, 6) == [9, 1]


def test_r1_limite_need_um_maior_que_remaining():
    # need = remaining + 1 cai no ramo insuficiente
    assert eat(4, 7, 6) == [10, 0]


def test_r1_limite_need_igual_remaining_zero():
    assert eat(9, 0, 0) == [9, 0]


# ---------------------------------------------------------------------------
# R1 - Valores-limite do intervalo permitido (0..1000)
# ---------------------------------------------------------------------------

def test_r1_limite_superior_todos_1000():
    # need == remaining == 1000 -> ramo suficiente
    assert eat(1000, 1000, 1000) == [2000, 0]


def test_r1_limite_superior_need_1000_remaining_999():
    # need > remaining -> come os 999 restantes
    assert eat(1000, 1000, 999) == [1999, 0]


def test_r1_limite_superior_remaining_1000_need_1():
    assert eat(1000, 1, 1000) == [1001, 999]


def test_r1_limite_inferior_todos_zero_com_estoque():
    assert eat(0, 0, 1000) == [0, 1000]


def test_r1_limite_inferior_need_zero_estoque_zero():
    assert eat(1000, 0, 0) == [1000, 0]


# ---------------------------------------------------------------------------
# R1 - Entradas fora do intervalo declarado (comportamento atual do codigo)
# ---------------------------------------------------------------------------

def test_r1_entrada_fora_intervalo_number_acima_de_1000():
    # O codigo nao valida limites; fixa o comportamento atual
    assert eat(1001, 5, 10) == [1006, 5]


def test_r1_entrada_fora_intervalo_need_acima_de_1000():
    assert eat(1, 1001, 1000) == [1001, 0]


def test_r1_entrada_fora_intervalo_remaining_acima_de_1000():
    assert eat(0, 1, 1001) == [1, 1000]


def test_r1_entrada_negativa_need_negativo_ramo_suficiente():
    # need < 0 satisfaz need <= remaining: soma o negativo e sobra remaining - need
    assert eat(5, -2, 3) == [3, 5]


def test_r1_entrada_negativa_remaining_negativo_ramo_insuficiente():
    # need > remaining negativo: retorna number + remaining (pode ser negativo)
    assert eat(5, 1, -3) == [2, 0]


def test_r1_entrada_negativa_number_negativo():
    assert eat(-4, 2, 5) == [-2, 3]


# ---------------------------------------------------------------------------
# R1 - Tipos de retorno e invariantes
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista_de_dois_elementos():
    resultado = eat(2, 3, 5)
    assert isinstance(resultado, list)
    assert len(resultado) == 2


def test_r1_invariante_soma_total_mais_sobra_no_ramo_suficiente():
    # total + sobra == number + remaining sempre que houver estoque suficiente
    number, need, remaining = 12, 5, 20
    total, sobra = eat(number, need, remaining)
    assert total + sobra == number + remaining


def test_r1_invariante_sobra_nunca_negativa_com_entradas_validas():
    for number in (0, 1, 500, 1000):
        for need in (0, 1, 500, 1000):
            for remaining in (0, 1, 500, 1000):
                _, sobra = eat(number, need, remaining)
                assert sobra >= 0


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import eat


def test_r1_fronteira_igualdade_need_remaining_valores_nao_nulos():
    # need == remaining no ramo suficiente: total = number + need, sobra = 0
    assert eat(3, 7, 7) == [10, 0]


def test_r1_fronteira_igualdade_need_remaining_pequenos():
    assert eat(0, 1, 1) == [1, 0]


def test_r1_fronteira_igualdade_need_remaining_grandes():
    assert eat(250, 500, 500) == [750, 0]


def test_r1_fronteira_igualdade_need_remaining_com_number_positivo():
    assert eat(8, 2, 2) == [10, 0]
