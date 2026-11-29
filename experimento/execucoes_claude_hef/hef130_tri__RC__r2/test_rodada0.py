import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 — Caso base: n == 0 (ramo "if n == 0")
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_lista_com_um_elemento():
    assert tri(0) == [1]


def test_r1_n_zero_tamanho_da_lista_e_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 — Inicialização: para n >= 1 a lista começa com [1, 3]
# (fronteira n == 0 vs n == 1)
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_sequencia_inicial():
    assert tri(1) == [1, 3]


def test_r1_n_um_tamanho_e_dois():
    assert len(tri(1)) == 2


def test_r1_primeiro_elemento_sempre_um_para_n_maior_igual_a_um():
    assert tri(1)[0] == 1


def test_r1_segundo_elemento_sempre_tres_para_n_maior_igual_a_um():
    assert tri(1)[1] == 3


# ---------------------------------------------------------------------------
# R1 — Tamanho da saída: n + 1 elementos
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 10, 20])
def test_r1_tamanho_da_saida_e_n_mais_um(n):
    assert len(tri(n)) == n + 1


# ---------------------------------------------------------------------------
# R1 — Ramo par: i % 2 == 0 → i / 2 + 1
# (valores de fronteira do módulo: i=2 é o primeiro par, i=3 o primeiro ímpar)
# ---------------------------------------------------------------------------

def test_r1_ramo_par_i2_retorna_2():
    # i=2 par: 2/2 + 1 = 2.0
    assert tri(2)[2] == 2


def test_r1_ramo_par_i4_retorna_3():
    # i=4 par: 4/2 + 1 = 3.0
    assert tri(4)[4] == 3


def test_r1_ramo_par_i6_retorna_4():
    # i=6 par: 6/2 + 1 = 4.0
    assert tri(6)[6] == 4


def test_r1_ramo_par_i8_retorna_5():
    assert tri(8)[8] == 5


# ---------------------------------------------------------------------------
# R1 — Ramo ímpar: i % 2 != 0 → my_tri[i-1] + my_tri[i-2] + (i + 3) / 2
# (fronteira: i=3 é o primeiro ímpar a partir do laço)
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_i3_retorna_8():
    # i=3 ímpar: my_tri[2] + my_tri[1] + 6/2 = 2 + 3 + 3 = 8.0
    assert tri(3)[3] == 8


def test_r1_ramo_impar_i5_valor_fixado():
    # sequência: [1, 3, 2.0, 8.0, 3.0] -> i=5: 3.0 + 8.0 + 8/2 = 15.0
    assert tri(5)[5] == 15




def test_r1_ramo_impar_usa_dois_anteriores_e_termo_i_mais_3_sobre_2():
    # i=3: soma dos dois anteriores + (3+3)/2
    resultado = tri(3)
    assert resultado[3] == resultado[2] + resultado[1] + (3 + 3) / 2


# ---------------------------------------------------------------------------
# R1 — Exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_tri3():
    assert tri(3) == [1, 3, 2, 8]


def test_r1_exemplo_docstring_tri2_prefixo():
    assert tri(2) == [1, 3, 2]


def test_r1_exemplo_docstring_tri4():
    assert tri(4) == [1, 3, 2, 8, 3]


# ---------------------------------------------------------------------------
# R1 — Sequência completa de valores fixados (regressão de valores)
# ---------------------------------------------------------------------------

def test_r1_sequencia_completa_tri5():
    assert tri(5) == [1, 3, 2, 8, 3, 15]






# ---------------------------------------------------------------------------
# R1 — Tipo dos elementos (divisão "/" produz float no código atual)
# ---------------------------------------------------------------------------

def test_r1_elementos_pares_sao_float_por_divisao_real():
    resultado = tri(4)
    assert isinstance(resultado[2], float)
    assert isinstance(resultado[4], float)


def test_r1_elementos_iniciais_sao_inteiros():
    resultado = tri(1)
    assert isinstance(resultado[0], int)
    assert isinstance(resultado[1], int)


# ---------------------------------------------------------------------------
# R1 — Entradas fora do domínio: comportamento atual para n < 0
# (range(2, n+1) vazio → retorna [1, 3])
# ---------------------------------------------------------------------------

def test_r1_n_negativo_menos_um_retorna_sequencia_inicial():
    assert tri(-1) == [1, 3]


def test_r1_n_negativo_grande_retorna_sequencia_inicial():
    assert tri(-10) == [1, 3]


# ---------------------------------------------------------------------------
# R1 — Determinismo: mesma entrada, mesma saída
# ---------------------------------------------------------------------------

def test_r1_chamadas_repetidas_retornam_mesmo_resultado():
    assert tri(6) == tri(6)


def test_r1_nao_compartilha_estado_entre_chamadas():
    primeiro = tri(3)
    primeiro.append(999)
    assert tri(3) == [1, 3, 2, 8]
