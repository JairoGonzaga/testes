import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 - Comportamento principal (exemplo da docstring e casos derivados)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_f5():
    # Exemplo explícito da especificação: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_n_zero_retorna_lista_vazia():
    # range(1, 1) é vazio: nenhum elemento é produzido
    assert f(0) == []


def test_r1_n_um_retorna_soma_de_1_ate_1():
    # i=1 é ímpar -> soma de 1 até 1 = 1
    assert f(1) == [1]


def test_r1_n_dois_primeiro_impar_segundo_par():
    # i=1 (ímpar) -> 1 ; i=2 (par) -> 2! = 2
    assert f(2) == [1, 2]


def test_r1_n_tres_ultimo_impar():
    # i=3 (ímpar) -> 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_n_quatro_ultimo_par():
    # i=4 (par) -> 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_r1_n_seis_sequencia_completa():
    # i=5 -> 15 ; i=6 -> 720
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_r1_n_sete_sequencia_completa():
    # i=7 (ímpar) -> 1+...+7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_r1_n_oito_sequencia_completa():
    # i=8 (par) -> 8! = 40320
    assert f(8) == [1, 2, 6, 24, 15, 720, 28, 40320]


def test_r1_tamanho_da_lista_igual_a_n():
    for n in range(0, 15):
        assert len(f(n)) == n


def test_r1_retorna_sempre_lista():
    assert isinstance(f(0), list)
    assert isinstance(f(1), list)
    assert isinstance(f(5), list)


# ---------------------------------------------------------------------------
# R2 - Ramo "i é par" (i % 2 == 0): elemento é o fatorial de i
# Valores-limite: i = 2 (primeiro par), i = 1 (primeiro ímpar, lado oposto)
# ---------------------------------------------------------------------------

def test_r2_primeiro_par_i2_e_fatorial():
    # i=2 é o menor par positivo -> 2! = 2
    assert f(2)[1] == 2


def test_r2_fatorial_de_4():
    assert f(4)[3] == 24


def test_r2_fatorial_de_6():
    assert f(6)[5] == 720


def test_r2_fatorial_de_8():
    assert f(8)[7] == 40320


def test_r2_fatorial_de_10():
    assert f(10)[9] == 3628800


def test_r2_todos_os_pares_ate_10_sao_fatoriais():
    resultado = f(10)
    esperado = {2: 2, 4: 24, 6: 720, 8: 40320, 10: 3628800}
    for i, val in esperado.items():
        assert resultado[i - 1] == val


# ---------------------------------------------------------------------------
# R3 - Ramo "i é ímpar" (else): elemento é a soma de 1 até i
# Valores-limite: i = 1 (primeiro ímpar), i = 3, i = 2 (lado oposto)
# ---------------------------------------------------------------------------

def test_r3_primeiro_impar_i1_soma_e_1():
    # i=1 -> soma de 1 até 1 = 1 (caso-limite do laço interno)
    assert f(1)[0] == 1


def test_r3_soma_de_1_ate_3():
    assert f(3)[2] == 6


def test_r3_soma_de_1_ate_5():
    assert f(5)[4] == 15


def test_r3_soma_de_1_ate_7():
    assert f(7)[6] == 28


def test_r3_soma_de_1_ate_9():
    assert f(9)[8] == 45


def test_r3_todos_os_impares_ate_9_sao_somas():
    resultado = f(9)
    esperado = {1: 1, 3: 6, 5: 15, 7: 28, 9: 45}
    for i, val in esperado.items():
        assert resultado[i - 1] == val


# ---------------------------------------------------------------------------
# R4 - Fronteira do laço principal range(1, n+1): limites inferior e superior
# ---------------------------------------------------------------------------

def test_r4_limite_inferior_n0_nao_itera():
    assert f(0) == []


def test_r4_limite_superior_inclui_n():
    # Para n=4 o último índice (i=4) deve ser incluído -> 4! = 24
    resultado = f(4)
    assert len(resultado) == 4
    assert resultado[-1] == 24


def test_r4_primeiro_elemento_sempre_corresponde_a_i1():
    for n in range(1, 12):
        assert f(n)[0] == 1


# ---------------------------------------------------------------------------
# R5 - Laço interno do fatorial (x *= j, j de 1 a i) e da soma (x += j)
# Valores-limite: i=2 (um passo no fatorial), i=1 (um passo na soma)
# ---------------------------------------------------------------------------

def test_r5_fatorial_com_um_unico_passo_interno():
    # i=2: laço interno roda j=1,2 -> 1*2 = 2
    assert f(2)[1] == 2


def test_r5_soma_com_um_unico_passo_interno():
    # i=1: laço interno roda j=1 -> 0+1 = 1
    assert f(1)[0] == 1


def test_r5_soma_cresce_quadraticamente_em_passos_internos():
    # soma 1..i é i*(i+1)/2 para i ímpar
    for i in [1, 3, 5, 7, 9, 11]:
        assert f(i)[i - 1] == i * (i + 1) // 2


# ---------------------------------------------------------------------------
# R6 - Entradas inválidas / fora do domínio
# O código não valida entrada: negativos produzem lista vazia (range vazio)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [-1, -5, -100])
def test_r6_negativos_retornam_lista_vazia(n):
    assert f(n) == []


def test_r6_tipo_float_levanta_typeerror():
    # range() não aceita float -> TypeError
    with pytest.raises(TypeError):
        f(3.0)


def test_r6_none_levanta_typeerror():
    with pytest.raises(TypeError):
        f(None)


def test_r6_string_levanta_typeerror():
    with pytest.raises(TypeError):
        f("5")
