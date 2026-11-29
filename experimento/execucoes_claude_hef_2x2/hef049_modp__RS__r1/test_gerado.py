import pytest

from alvo import modp


# R1 — Retorna 2^n mod p (exemplos da docstring)

def test_r1_docstring_exemplo_3_5():
    assert modp(3, 5) == 3


def test_r1_docstring_exemplo_1101_101():
    assert modp(1101, 101) == 2


def test_r1_docstring_exemplo_0_101():
    assert modp(0, 101) == 1


def test_r1_docstring_exemplo_3_11():
    assert modp(3, 11) == 8


def test_r1_docstring_exemplo_100_101():
    assert modp(100, 101) == 1


# R1 — Caso base: laço não executa quando n == 0 (ret permanece 1)

def test_r1_n_zero_retorna_1_independente_de_p():
    assert modp(0, 2) == 1
    assert modp(0, 7) == 1
    assert modp(0, 1000) == 1


def test_r1_n_zero_com_p_1_retorna_1_sem_reducao():
    # O laço não roda, portanto o módulo nunca é aplicado: retorna 1 mesmo com p == 1
    assert modp(0, 1) == 1


# R1 — Valores-limite de n (laço executa 0, 1, 2 vezes)

def test_r1_n_um_p_maior_que_2():
    assert modp(1, 5) == 2


def test_r1_n_um_p_igual_2_reduz_para_zero():
    assert modp(1, 2) == 0


def test_r1_n_dois_p_igual_2():
    assert modp(2, 2) == 0


def test_r1_n_dois_p_igual_3():
    assert modp(2, 3) == 1


def test_r1_n_um_p_igual_1():
    assert modp(1, 1) == 0


def test_r1_n_dois_p_igual_1():
    assert modp(2, 1) == 0


# R1 — Valores-limite de p (o módulo ocorre ou não a cada iteração)

def test_r1_p_igual_2_sempre_zero_para_n_positivo():
    assert modp(1, 2) == 0
    assert modp(5, 2) == 0
    assert modp(10, 2) == 0


def test_r1_p_igual_3_ciclo_pequeno():
    assert modp(0, 3) == 1
    assert modp(1, 3) == 2
    assert modp(2, 3) == 1
    assert modp(3, 3) == 2


def test_r1_p_maior_que_2n_nao_reduz():
    # 2^5 = 32 < 100: nenhuma redução efetiva
    assert modp(5, 100) == 32


def test_r1_p_igual_2n_reduz_para_zero():
    # 2^5 = 32, p = 32 -> 0
    assert modp(5, 32) == 0


def test_r1_p_igual_2n_mais_1():
    # 2^5 = 32, p = 33 -> 32
    assert modp(5, 33) == 32


def test_r1_p_igual_2n_menos_1():
    # 2^5 = 32, p = 31 -> 1 (2^5 mod 31)
    assert modp(5, 31) == 1


# R1 — Valores grandes de n (sem overflow, pois Python usa inteiros arbitrários)

def test_r1_n_grande_1101_p_maior_primo():
    assert modp(1101, 1000000007) == pow(2, 1101, 1000000007)


def test_r1_n_grande_100_p_101_ciclo():
    assert modp(100, 101) == 1


# R1 — Entradas de p não positivas e negativas (comportamento atual do Python)

def test_r1_p_zero_levanta_zero_division_quando_laco_executa():
    with pytest.raises(ZeroDivisionError):
        modp(1, 0)


def test_r1_p_zero_sem_laco_retorna_1():
    # Laço não roda, então % não é avaliado
    assert modp(0, 0) == 1


def test_r1_p_negativo_resultado_no_intervalo_do_python():
    # Python: (2 * 1) % -5 == -3
    assert modp(1, -5) == -3


def test_r1_p_negativo_multiplas_iteracoes():
    # ret: 1 -> 2 % -5 = -3 -> (2*-3) % -5 = -6 % -5 = -1
    assert modp(2, -5) == -1


def test_r1_p_negativo_sem_laco_retorna_1():
    assert modp(0, -7) == 1


# R1 — Entradas de n negativo (range(n) é vazio: retorna 1)

def test_r1_n_negativo_retorna_1():
    assert modp(-1, 5) == 1


def test_r1_n_negativo_grande_retorna_1():
    assert modp(-1000, 101) == 1


def test_r1_n_negativo_com_p_1_retorna_1():
    assert modp(-3, 1) == 1


# R1 — Tipos não inteiros (comportamento atual)

def test_r1_n_float_levanta_type_error():
    with pytest.raises(TypeError):
        modp(2.0, 5)


def test_r1_p_float_mantem_resultado_float():
    assert modp(3, 5.0) == 3.0


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        modp(None, 5)


def test_r1_p_none_sem_laco_retorna_1():
    assert modp(0, None) == 1


def test_r1_p_none_com_laco_levanta_type_error():
    with pytest.raises(TypeError):
        modp(1, None)
