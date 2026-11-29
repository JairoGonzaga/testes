import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 — Para cada índice i (começando em 1) até n:
#      i par  -> fatorial de i
#      i ímpar -> soma de 1 até i
# ---------------------------------------------------------------------------


def test_r1_exemplo_da_docstring_f5():
    # Exemplo oficial: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_n_zero_retorna_lista_vazia():
    # Limite inferior: range(1, 1) é vazio
    assert f(0) == []


def test_r1_n_negativo_retorna_lista_vazia():
    # range(1, n+1) com n negativo é vazio
    assert f(-1) == []
    assert f(-10) == []


def test_r1_n_um_retorna_soma_do_indice_1():
    # i=1 é ímpar -> soma 1..1 = 1
    assert f(1) == [1]


def test_r1_n_dois_primeiro_par_fatorial():
    # i=1 ímpar -> 1; i=2 par -> 2! = 2
    assert f(2) == [1, 2]


def test_r1_n_tres_primeiro_impar_apos_par():
    # i=3 ímpar -> 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_n_quatro_primeiro_par_com_fatorial_maior():
    # i=4 par -> 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_r1_n_seis_fronteira_com_pares_e_impares_alternados():
    # i=5 ímpar -> 15 ; i=6 par -> 720
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_r1_n_sete_ultimo_impar_apos_sequencia():
    # i=7 ímpar -> 1+...+7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_r1_n_oito_par_fatorial_8():
    # i=8 par -> 8! = 40320
    assert f(8) == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_r1_tamanho_da_lista_igual_a_n():
    # A lista deve ter exatamente n elementos para n >= 0
    for n in range(0, 15):
        assert len(f(n)) == n


# ---------------------------------------------------------------------------
# R1 — Ramo "i par" (fatorial): valores-limite de paridade
# ---------------------------------------------------------------------------


def test_r1_ramo_par_indice_2_eh_fatorial_2():
    # Limite: menor par positivo; i%2 == 0 -> fatorial = 2
    assert f(2)[1] == 2


def test_r1_ramo_par_indice_4_eh_fatorial_24():
    assert f(4)[3] == 24


def test_r1_ramo_par_indice_10_eh_fatorial_3628800():
    assert f(10)[9] == 3628800


def test_r1_ramo_par_fatorial_1_em_nenhum_caso_par():
    # Fatorial de 1 nunca aparece no ramo par (i=1 é ímpar)
    result = f(1)
    assert result == [1]  # aqui 1 vem da soma, não do fatorial


# ---------------------------------------------------------------------------
# R1 — Ramo "i ímpar" (soma 1..i): valores-limite de paridade
# ---------------------------------------------------------------------------


def test_r1_ramo_impar_indice_1_soma_1():
    # Limite inferior do ramo ímpar
    assert f(1)[0] == 1


def test_r1_ramo_impar_indice_3_soma_6():
    assert f(3)[2] == 6


def test_r1_ramo_impar_indice_9_soma_45():
    assert f(9)[8] == 45


def test_r1_ramo_impar_indice_11_soma_66():
    assert f(11)[10] == 66


# ---------------------------------------------------------------------------
# R1 — Laços internos: comportamento de acumulação
# ---------------------------------------------------------------------------


def test_r1_fatorial_acumula_produto_completo():
    # Garante que o produto percorre 1..i inteiro (não só até i-1)
    assert f(6)[5] == 720


def test_r1_soma_acumula_todos_os_termos():
    # Garante que a soma percorre 1..i inteiro
    assert f(7)[6] == 28


def test_r1_lista_retornada_e_nova_a_cada_chamada():
    # Não deve haver estado compartilhado entre chamadas
    a = f(4)
    b = f(4)
    assert a == b
    assert a is not b


# ---------------------------------------------------------------------------
# Entradas de tipo inválido (comportamento atual: exceção do Python)
# ---------------------------------------------------------------------------


def test_r1_entrada_float_levanta_type_error():
    # range() não aceita float -> TypeError
    with pytest.raises(TypeError):
        f(3.0)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        f(None)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        f("5")
