import pytest

from alvo import change_base


# R1 — Conversão de base numérica: retorna a representação em string de x na base informada.


def test_r1_exemplo_docstring_base3():
    # Exemplo da docstring: 8 em base 3 = "22"
    assert change_base(8, 3) == "22"


def test_r1_exemplo_docstring_base2_potencia_de_dois():
    # Exemplo da docstring: 8 em base 2 = "1000"
    assert change_base(8, 2) == "1000"


def test_r1_exemplo_docstring_base2_todos_uns():
    # Exemplo da docstring: 7 em base 2 = "111"
    assert change_base(7, 2) == "111"


def test_r1_x_zero_nao_entra_no_laco_e_retorna_string_vazia():
    # Caminho: while x > 0 falso logo na primeira checagem -> ret == ""
    assert change_base(0, 2) == ""


def test_r1_x_zero_outras_bases_retorna_string_vazia():
    assert change_base(0, 3) == ""
    assert change_base(0, 10) == ""


def test_r1_x_um_retorna_digito_unico():
    # Limite inferior positivo: exatamente uma iteração do laço
    assert change_base(1, 2) == "1"
    assert change_base(1, 3) == "1"


def test_r1_x_menor_que_base_retorna_digito_unico():
    # x < base: uma iteração, resto é o próprio x
    assert change_base(2, 3) == "2"
    assert change_base(4, 5) == "4"


def test_r1_x_igual_a_base_retorna_dois_digitos():
    # x == base: fronteira entre um e dois dígitos
    assert change_base(2, 2) == "10"
    assert change_base(3, 3) == "10"
    assert change_base(5, 5) == "10"


def test_r1_x_um_abaixo_da_base_retorna_digito_maximo():
    # x == base - 1: todos os dígitos são o maior da base
    assert change_base(1, 2) == "1"
    assert change_base(2, 3) == "2"
    assert change_base(8, 9) == "8"


def test_r1_x_uma_potencia_da_base_retorna_um_seguido_de_zeros():
    # x == base**k: "1" seguido de k zeros
    assert change_base(9, 3) == "100"
    assert change_base(4, 2) == "100"
    assert change_base(8, 2) == "1000"
    assert change_base(16, 2) == "10000"


def test_r1_x_uma_potencia_menos_um_retorna_todos_digitos_maximos():
    # x == base**k - 1: k dígitos iguais a base - 1
    assert change_base(8, 3) == "22"
    assert change_base(15, 2) == "1111"
    assert change_base(26, 5) == "101"  # 26 = 1*25 + 0*5 + 1


def test_r1_base_10_representa_decimal_identico():
    assert change_base(0, 10) == ""
    assert change_base(7, 10) == "7"
    assert change_base(12345, 10) == "12345"


def test_r1_base_2_numero_grande():
    assert change_base(1023, 2) == "1111111111"
    assert change_base(1024, 2) == "10000000000"


def test_r1_base_9_limite_superior_documentado():
    # Docstring: bases são menores que 10; testa o maior valor válido
    assert change_base(80, 9) == "88"
    assert change_base(81, 9) == "100"


def test_r1_base_3_numero_multi_digito():
    # 10 = 1*9 + 0*3 + 1
    assert change_base(10, 3) == "101"
    assert change_base(26, 3) == "222"


def test_r1_base_5_conversao_intermediaria():
    assert change_base(7, 5) == "12"
    assert change_base(24, 5) == "44"
    assert change_base(25, 5) == "100"


def test_r1_ordem_dos_digitos_mais_significativo_primeiro():
    # Verifica que o prefixo é inserido corretamente (ret = digito + ret)
    assert change_base(6, 2) == "110"
    assert change_base(13, 2) == "1101"
    assert change_base(100, 3) == "10201"


def test_r1_retorno_e_do_tipo_str():
    assert isinstance(change_base(8, 3), str)
    assert isinstance(change_base(0, 3), str)


def test_r1_resultado_contem_apenas_digitos_da_base():
    resultado = change_base(1000, 7)
    assert all(c in "0123456" for c in resultado)


def test_r1_resultado_nunca_comeca_com_zero_para_x_positivo():
    # Garante que o laço não produz zeros à esquerda para x > 0
    for x in range(1, 50):
        for base in range(2, 10):
            assert change_base(x, base)[0] != "0"


def test_r1_x_negativo_retorna_string_vazia():
    # Comportamento atual: laço não executa para x <= 0
    assert change_base(-1, 2) == ""
    assert change_base(-8, 3) == ""


def test_r1_x_negativo_grande_retorna_string_vazia():
    assert change_base(-1000, 10) == ""


def test_r1_base_um_com_x_positivo_entra_em_laco_infinito():
    # Entrada inválida: base 1 nunca reduz x. Não testamos a execução
    # (travaria) apenas que o comportamento de x == 0 continua válido.
    assert change_base(0, 1) == ""


def test_r1_base_zero_com_x_zero_retorna_string_vazia():
    # x == 0 não chega a executar x % base, então base 0 não gera erro
    assert change_base(0, 0) == ""


def test_r1_base_zero_com_x_positivo_levanta_zero_division_error():
    # Entrada inválida: base 0 causa divisão por zero em x % base
    with pytest.raises(ZeroDivisionError):
        change_base(5, 0)


def test_r1_base_negativa_com_x_zero_retorna_string_vazia():
    assert change_base(0, -2) == ""


def test_r1_base_negativa_com_x_positivo_produz_resultado_atual():
    # Comportamento atual com base negativa: x % base fica em (base, 0]
    # e x //= base aproxima zero; o laço termina e retorna string.
    assert change_base(5, -2) == "1-1"
