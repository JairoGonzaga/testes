import pytest
from alvo import double_the_difference


# ---------------------------------------------------------------------------
# R1 — Soma dos quadrados dos números ÍMPARES, ignorando negativos e não inteiros
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_misto_com_zero_e_par():
    # double_the_difference([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_exemplo_da_docstring_apenas_negativos_e_zero():
    # double_the_difference([-1, -2, 0]) == 0
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_exemplo_da_docstring_impar_positivo_e_par_negativo():
    # double_the_difference([9, -2]) == 81
    assert double_the_difference([9, -2]) == 81


def test_r1_exemplo_da_docstring_apenas_zero():
    # double_the_difference([0]) == 0
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    assert double_the_difference([]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminho do filtro `i > 0` (lado negativo / limite zero)
# ---------------------------------------------------------------------------

def test_r1_negativo_impar_e_ignorado():
    # -1 é ímpar, mas i > 0 é falso
    assert double_the_difference([-1]) == 0


def test_r1_negativo_impar_nao_contribui_com_positivos():
    assert double_the_difference([-3, 3]) == 9


def test_r1_zero_e_ignorado_mesmo_sendo_par():
    assert double_the_difference([0, 0, 0]) == 0


def test_r1_limite_menos_um_e_ignorado():
    assert double_the_difference([-1]) == 0


def test_r1_limite_um_positivo_impar_e_considerado():
    # menor valor positivo ímpar: 1 > 0 e 1 % 2 != 0
    assert double_the_difference([1]) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho do filtro `i % 2 != 0` (ímpar vs. par)
# ---------------------------------------------------------------------------

def test_r1_par_positivo_e_ignorado():
    assert double_the_difference([2]) == 0


def test_r1_apenas_pares_positivos_retorna_zero():
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_r1_limite_par_menor_positivo_ignorado():
    # 2 é o menor inteiro positivo par
    assert double_the_difference([2]) == 0


def test_r1_limite_impar_menor_positivo_considerado():
    # 1 é o menor inteiro positivo ímpar
    assert double_the_difference([1]) == 1


def test_r1_impar_grande_e_elevado_ao_quadrado():
    assert double_the_difference([101]) == 101 ** 2


# ---------------------------------------------------------------------------
# R1 — Caminho do filtro `"." not in str(i)` (não inteiros são ignorados)
# ---------------------------------------------------------------------------

def test_r1_float_impar_com_parte_decimal_e_ignorado():
    # 3.0 é ímpar em valor, mas str(3.0) == "3.0" contém "."
    assert double_the_difference([3.0]) == 0


def test_r1_float_nao_inteiro_e_ignorado():
    assert double_the_difference([1.5, 2.5, 3.7]) == 0


def test_r1_float_misto_com_inteiros_impares_so_soma_inteiros():
    # 1 e 3 são inteiros ímpares; 3.0 e 1.5 são ignorados
    assert double_the_difference([1, 3.0, 1.5, 3]) == 1 + 9


def test_r1_float_pequeno_com_ponto_e_ignorado():
    assert double_the_difference([0.5]) == 0


def test_r1_float_negativo_com_ponto_e_ignorado():
    assert double_the_difference([-1.0]) == 0


# ---------------------------------------------------------------------------
# R1 — Combinações dos três filtros (cobertura de caminhos compostos)
# ---------------------------------------------------------------------------

def test_r1_todos_os_filtros_reprovam_retorna_zero():
    # negativo, par, zero, float com ponto
    assert double_the_difference([-5, -2, 0, 4, 2.0, -1.0]) == 0


def test_r1_mistura_completa_aplica_apenas_os_validos():
    # válidos: 1 (ímpar positivo inteiro) e 7 (ímpar positivo inteiro)
    # ignorados: -3 (negativo), 4 (par), 0 (zero), 5.0 (float com ponto)
    lst = [-3, 1, 4, 0, 5.0, 7]
    assert double_the_difference(lst) == 1 + 49


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([3, 1, 2]) == double_the_difference([1, 2, 3])


def test_r1_duplicatas_sao_somadas_separadamente():
    assert double_the_difference([3, 3, 3]) == 27


def test_r1_lista_so_com_invalidos_retorna_zero():
    assert double_the_difference([-1, 0, 2, 4, 1.5]) == 0


# ---------------------------------------------------------------------------
# R1 — Valores grandes e tipos de retorno (fixação do comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_soma_de_quadrados_de_valores_grandes():
    assert double_the_difference([1001, 2001]) == 1001 ** 2 + 2001 ** 2


def test_r1_retorno_do_tipo_int_para_entradas_inteiras():
    resultado = double_the_difference([1, 3])
    assert isinstance(resultado, int)
    assert resultado == 10


def test_r1_lista_vazia_retorna_inteiro_zero():
    resultado = double_the_difference([])
    assert isinstance(resultado, int)
    assert resultado == 0


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import double_the_difference


class _ImparComLimiteZero:
    """Objeto ímpar cuja comparação com 0 retorna True para '>=' e False para '>'."""

    def __gt__(self, other):
        return False

    def __ge__(self, other):
        return True

    def __mod__(self, other):
        return 1

    def __pow__(self, other):
        return 99

    def __str__(self):
        return "X"


def test_r2_objeto_que_so_satisfaz_maior_ou_igual_zero_e_ignorado():
    # No original, `i > 0` é falso, então o objeto é descartado.
    # Na mutação `>=`, o objeto passaria no filtro e contribuiria com 99.
    assert double_the_difference([_ImparComLimiteZero()]) == 0


def test_r2_objeto_nao_satisfaz_maior_zero_mesmo_com_str_valido_ignorado():
    class _Falso:
        def __gt__(self, other):
            return False

        def __ge__(self, other):
            return True

        def __mod__(self, other):
            return 1

        def __pow__(self, other):
            return 5

        def __str__(self):
            return "7"

    assert double_the_difference([_Falso()]) == 0
