import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 — Comportamento principal (exemplo da docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_f5():
    # Exemplo explícito da especificação: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_tamanho_do_resultado_igual_a_n():
    # O retorno deve ter exatamente n elementos
    for n in range(1, 15):
        assert len(f(n)) == n


def test_r1_retorna_lista():
    assert isinstance(f(3), list)


# ---------------------------------------------------------------------------
# R1 — Ramo par (i % 2 == 0): fatorial de i
# ---------------------------------------------------------------------------

def test_r1_par_primeiro_indice_par_i2_e_fatorial_2():
    # i = 2 (menor índice par): 2! = 2
    assert f(2) == [1, 2]


def test_r1_par_i4_fatorial():
    # i = 4: 4! = 24 (posição 4 da lista)
    assert f(4) == [1, 2, 6, 24]


def test_r1_par_i6_fatorial():
    # i = 6: 6! = 720
    assert f(6)[5] == 720


def test_r1_par_i8_fatorial():
    # i = 8: 8! = 40320
    assert f(8)[7] == 40320


def test_r1_par_i10_fatorial():
    # i = 10: 10! = 3628800
    assert f(10)[9] == 3628800


# ---------------------------------------------------------------------------
# R1 — Ramo ímpar (else, i % 2 != 0): soma de 1 a i
# ---------------------------------------------------------------------------

def test_r1_impar_i1_soma_limite_inferior():
    # i = 1 (menor valor de i, ímpar): soma 1..1 = 1
    assert f(1) == [1]


def test_r1_impar_i3_soma():
    # i = 3: 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_impar_i5_soma():
    # i = 5: 1+2+3+4+5 = 15
    assert f(5)[4] == 15


def test_r1_impar_i7_soma():
    # i = 7: 1+...+7 = 28
    assert f(7)[6] == 28


def test_r1_impar_i9_soma():
    # i = 9: 1+...+9 = 45
    assert f(9)[8] == 45


# ---------------------------------------------------------------------------
# R1 — Valores-limite da fronteira par/ímpar (i%2 == 0 vs != 0)
# ---------------------------------------------------------------------------

def test_r1_fronteira_i1_ramo_impar_i2_ramo_par():
    # Transição ímpar -> par nos primeiros índices
    assert f(2) == [1, 2]  # i=1 usa soma (1), i=2 usa fatorial (2)


def test_r1_fronteira_i_ímpar_e_par_consecutivos():
    # Verifica alternância correta entre os dois ramos
    resultado = f(6)
    assert resultado == [1, 2, 6, 24, 15, 720]


# ---------------------------------------------------------------------------
# R1 — Limites de n (valores-limite do laço range(1, n+1))
# ---------------------------------------------------------------------------

def test_r1_limite_n_zero_retorna_lista_vazia():
    # range(1, 1) é vazio -> lista vazia
    assert f(0) == []


def test_r1_limite_n_um_retorna_um_elemento():
    assert f(1) == [1]


def test_r1_limite_n_dois_retorna_dois_elementos():
    assert f(2) == [1, 2]


def test_r1_limite_n_tres_retorna_tres_elementos():
    assert f(3) == [1, 2, 6]


def test_r1_limite_n_negativo_retorna_lista_vazia():
    # range(1, n+1) com n negativo é vazio
    assert f(-1) == []
    assert f(-10) == []


def test_r1_limite_n_grande_comprimento():
    resultado = f(20)
    assert len(resultado) == 20
    assert resultado[0] == 1
    assert resultado[19] == 2432902008176640000  # 20!


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (tipos não inteiros)
# O código atual não valida tipos: float quebra no range(); bool e None também.
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_float_levanta_typeerror():
    # range() não aceita float
    with pytest.raises(TypeError):
        f(3.0)


def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        f(None)


def test_r1_entrada_invalida_string_levanta_typeerror():
    with pytest.raises(TypeError):
        f("5")


def test_r1_entrada_bool_true_comporta_se_como_um():
    # bool é subclasse de int: True == 1
    assert f(True) == [1]


def test_r1_entrada_bool_false_comporta_se_como_zero():
    assert f(False) == []


# ---------------------------------------------------------------------------
# R1 — Consistência de determinismo e independência entre chamadas
# ---------------------------------------------------------------------------

def test_r1_chamadas_repetidas_sao_deterministicas():
    assert f(7) == f(7)


def test_r1_nao_compartilha_estado_entre_chamadas():
    primeiro = f(4)
    segundo = f(2)
    assert primeiro == [1, 2, 6, 24]
    assert segundo == [1, 2]


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import f


def test_r1_fatorial_i2_valor_exato_isolado():
    # Índice par i=2 deve valer exatamente 2! = 2 (não 4)
    resultado = f(2)
    assert resultado[1] == 2


def test_r1_fatorial_i2_nao_e_multiplicado_por_dois():
    # Garante que o produto parte de 1 e não de 2
    assert f(2)[1] != 4


def test_r1_fatorial_i4_valor_exato_isolado():
    # 4! = 24, não 48 (como ocorreria se o produto partisse de 2)
    assert f(4)[3] == 24


def test_r1_fatorial_i6_valor_exato_isolado():
    # 6! = 720, não 1440
    assert f(6)[5] == 720


def test_r1_fatorial_i2_com_n_igual_a_dois_lista_completa():
    # Lista completa para n=2: [soma(1)=1, 2!=2]
    assert f(2) == [1, 2]
    assert f(2)[1] == 2


def test_r1_fatorial_todos_os_pares_ate_n10():
    # Verifica todos os índices pares contra fatoriais calculados independentemente
    import math
    resultado = f(10)
    for i in range(1, 11):
        if i % 2 == 0:
            assert resultado[i - 1] == math.factorial(i)
        else:
            assert resultado[i - 1] == i * (i + 1) // 2


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import f


def test_r1_soma_impar_i1_valor_exato_isolado():
    # Soma 1..1 = 1; se o acumulador começar em 1, daria 2
    assert f(1)[0] == 1


def test_r1_soma_impar_i3_valor_exato_isolado():
    # Soma 1..3 = 6; acumulador deslocado daria 7
    assert f(3)[2] == 6


def test_r1_soma_impar_i5_valor_exato_isolado():
    # Soma 1..5 = 15; acumulador deslocado daria 16
    assert f(5)[4] == 15


def test_r1_soma_impar_i7_valor_exato_isolado():
    # Soma 1..7 = 28; acumulador deslocado daria 29
    assert f(7)[6] == 28


def test_r1_soma_impar_i9_valor_exato_isolado():
    # Soma 1..9 = 45; acumulador deslocado daria 46
    assert f(9)[8] == 45


def test_r1_soma_impar_todos_ate_n11_contra_formula_fechada():
    # Compara todos os índices ímpares com n(n+1)/2 calculado independentemente
    resultado = f(11)
    for i in range(1, 12, 2):
        assert resultado[i - 1] == i * (i + 1) // 2


def test_r1_soma_impar_nao_depende_de_offset_no_acumulador():
    # A diferença entre cada soma ímpar e sua versão deslocada deve ser exatamente 1
    resultado = f(9)
    for i in (1, 3, 5, 7, 9):
        assert resultado[i - 1] == sum(range(1, i + 1))
