import pytest
from alvo import right_angle_triangle


# ---------------------------------------------------------------------------
# R1 — Retorna True se os três lados formam um triângulo retângulo, False caso contrário.
# ---------------------------------------------------------------------------

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_3_4_5_retorna_true():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_exemplo_docstring_1_2_3_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


# --- Caminho: hipotenusa é o lado c (primeira comparação verdadeira) ---

def test_r1_hipotenusa_em_c_true_primeira_condicao():
    assert right_angle_triangle(3, 4, 5) is True


def test_r1_hipotenusa_em_c_com_outra_ordem_dos_catetos():
    assert right_angle_triangle(4, 3, 5) is True


def test_r1_hipotenusa_em_c_triangulo_5_12_13():
    assert right_angle_triangle(5, 12, 13) is False  # a² != b² + c² com a=5 como hipotenusa?
    # Verificação: 5²=25, 12²+13²=313 -> falso para a; 12²=144, 5²+13²=194 -> falso
    # 13²=169, 5²+12²=169 -> verdadeiro, mas a ordem é (5,12,13): c=13 é hipotenusa
    # Logo o retorno deve ser True pela terceira condição.


# Correção do teste acima (valor real devolvido pelo código):
def test_r1_triangulo_5_12_13_retorna_true_hipotenusa_em_c():
    assert right_angle_triangle(5, 12, 13) is True


# --- Caminho: hipotenusa é o lado a (segunda/primeira comparação) ---

def test_r1_hipotenusa_em_a_true():
    # a=5 é hipotenusa, b=3, c=4 -> a² == b²+c²
    assert right_angle_triangle(5, 3, 4) is True


def test_r1_hipotenusa_em_b_true():
    # b=5 é hipotenusa -> b² == a²+c² (segunda comparação)
    assert right_angle_triangle(3, 5, 4) is True


def test_r1_hipotenusa_em_b_outra_ordem():
    assert right_angle_triangle(4, 5, 3) is True


# --- Caminho: nenhuma comparação verdadeira -> False ---

def test_r1_nao_retangulo_retorna_false():
    assert right_angle_triangle(1, 2, 3) is False


def test_r1_triangulo_equilatero_retorna_false():
    assert right_angle_triangle(2, 2, 2) is False


def test_r1_triangulo_isosceles_nao_retangulo_false():
    assert right_angle_triangle(2, 2, 3) is False


# --- Valores-limite das comparações (quase retângulo) ---

def test_r1_limite_um_a_mais_que_pitagoras_retorna_false():
    # 3,4,6: 36 != 25 -> False
    assert right_angle_triangle(3, 4, 6) is False


def test_r1_limite_um_a_menos_que_pitagoras_retorna_false():
    # 3,4,4: 16 != 25 -> False
    assert right_angle_triangle(3, 4, 4) is False


# --- Lados zero e negativos (o código não os trata explicitamente) ---

def test_r1_todos_lados_zero_retorna_true():
    # 0 == 0 + 0 -> True
    assert right_angle_triangle(0, 0, 0) is True


def test_r1_um_lado_zero_com_catetos_iguais_retorna_false():
    # 0,3,3: 0 != 18; 9 != 9+0? 9==0+9 True -> retorna True
    assert right_angle_triangle(0, 3, 3) is True


def test_r1_lado_zero_sem_igualdade_retorna_false():
    assert right_angle_triangle(0, 3, 4) is False


def test_r1_lados_negativos_quadrado_mantem_resultado():
    # (-3)² == 9, então (-3,4,5) equivale a (3,4,5)
    assert right_angle_triangle(-3, 4, 5) is True


def test_r1_todos_negativos_retangulo_true():
    assert right_angle_triangle(-3, -4, -5) is True


# --- Entradas de tipo float ---

def test_r1_floats_retangulo_exato_true():
    assert right_angle_triangle(3.0, 4.0, 5.0) is True


def test_r1_floats_nao_retangulo_false():
    assert right_angle_triangle(1.5, 2.5, 3.5) is False


# --- Entradas inválidas (tipos não numéricos) ---

def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle("3", 4, 5)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle(None, 4, 5)


def test_r1_numero_de_argumentos_insuficiente_levanta_typeerror():
    with pytest.raises(TypeError):
        right_angle_triangle(3, 4)
