import math

import pytest

from alvo import triangle_area


# R1 - Area de triangulo = base * altura / 2, retorno float


def test_r1_exemplo_da_docstring():
    assert triangle_area(5, 3) == 7.5


def test_r1_retorna_float():
    resultado = triangle_area(5, 3)
    assert isinstance(resultado, float)


def test_r1_base_e_altura_inteiras_resultado_par():
    assert triangle_area(4, 6) == 12.0


def test_r1_base_e_altura_inteiras_resultado_impar():
    assert triangle_area(3, 3) == 4.5


def test_r1_base_zero_retorna_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_altura_zero_retorna_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_ambos_zero_retorna_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_valores_um():
    assert triangle_area(1, 1) == 0.5


def test_r1_valores_um_e_dois():
    assert triangle_area(1, 2) == 1.0


def test_r1_valores_dois_e_um():
    assert triangle_area(2, 1) == 1.0


def test_r1_base_negativa_resulta_em_area_negativa():
    assert triangle_area(-5, 3) == -7.5


def test_r1_altura_negativa_resulta_em_area_negativa():
    assert triangle_area(5, -3) == -7.5


def test_r1_ambos_negativos_resulta_em_area_positiva():
    assert triangle_area(-5, -3) == 7.5


def test_r1_valores_decimais():
    assert triangle_area(2.5, 4.0) == 5.0


def test_r1_valores_decimais_fracionarios():
    assert triangle_area(0.5, 0.5) == 0.125


def test_r1_valores_grandes():
    assert triangle_area(1_000_000, 2_000_000) == 1_000_000_000_000.0


def test_r1_valores_muito_pequenos():
    assert triangle_area(1e-10, 1e-10) == pytest.approx(5e-21)


def test_r1_base_float_e_altura_int():
    assert triangle_area(5.0, 3) == 7.5


def test_r1_base_int_e_altura_float():
    assert triangle_area(5, 3.0) == 7.5


def test_r1_divisao_resulta_em_fracao_exata():
    assert triangle_area(7, 3) == 10.5


def test_r1_comutatividade_do_produto():
    assert triangle_area(7, 3) == triangle_area(3, 7)


def test_r1_resultado_e_metade_do_produto():
    a, h = 9, 4
    assert triangle_area(a, h) == (a * h) / 2.0


def test_r1_infinito_na_base_resulta_em_infinito():
    assert math.isinf(triangle_area(float("inf"), 2))


def test_r1_infinito_na_altura_resulta_em_infinito():
    assert math.isinf(triangle_area(2, float("inf")))


def test_r1_nan_na_base_propaga_nan():
    assert math.isnan(triangle_area(float("nan"), 2))


def test_r1_nan_na_altura_propaga_nan():
    assert math.isnan(triangle_area(2, float("nan")))


def test_r1_base_string_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area("5", 3)


def test_r1_altura_string_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, "3")


def test_r1_base_none_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 3)


def test_r1_altura_none_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, None)


def test_r1_ausencia_de_argumentos_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area()


def test_r1_falta_um_argumento_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(5)


def test_r1_argumentos_extras_levantam_type_error():
    with pytest.raises(TypeError):
        triangle_area(5, 3, 1)
