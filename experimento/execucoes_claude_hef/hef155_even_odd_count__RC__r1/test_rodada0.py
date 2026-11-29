import pytest
from alvo import even_odd_count


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_negativo_docstring():
    # even_odd_count(-12) ==> (1, 1)
    assert even_odd_count(-12) == (1, 1)


def test_r1_exemplo_positivo_docstring():
    # even_odd_count(123) ==> (1, 2)
    assert even_odd_count(123) == (1, 2)


# ---------------------------------------------------------------------------
# R1 - Caminho do laço e do if/else: dígito par (ramo "if")
# ---------------------------------------------------------------------------

def test_r1_unico_digito_par_conta_como_par():
    assert even_odd_count(2) == (1, 0)


def test_r1_unico_digito_impar_conta_como_impar():
    assert even_odd_count(1) == (0, 1)


def test_r1_todos_digitos_pares():
    assert even_odd_count(2468) == (4, 0)


def test_r1_todos_digitos_impares():
    assert even_odd_count(13579) == (0, 5)


def test_r1_mistura_pares_e_impares():
    assert even_odd_count(1234567890) == (5, 5)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de zero (0 é par e tem um único dígito)
# ---------------------------------------------------------------------------

def test_r1_zero_e_digito_par():
    assert even_odd_count(0) == (1, 0)


# ---------------------------------------------------------------------------
# R1 - Uso de abs(): sinal não altera a contagem
# ---------------------------------------------------------------------------

def test_r1_negativo_ignora_sinal_de_menos():
    assert even_odd_count(-123) == even_odd_count(123) == (1, 2)


def test_r1_negativo_de_um_digito_par():
    assert even_odd_count(-4) == (1, 0)


def test_r1_negativo_de_um_digito_impar():
    assert even_odd_count(-7) == (0, 1)


def test_r1_negativo_zero_equivale_a_zero():
    assert even_odd_count(-0) == (1, 0)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de tamanho (um, dois e muitos dígitos)
# ---------------------------------------------------------------------------



def test_r1_dois_digitos_impares():
    assert even_odd_count(11) == (0, 2)




def test_r1_numero_grande_com_muitos_digitos():
    assert even_odd_count(9876543210) == (5, 5)


def test_r1_numero_com_zeros_intermediarios():
    assert even_odd_count(1001) == (2, 2)


# ---------------------------------------------------------------------------
# R1 - Valores-limite de paridade nos dígitos de borda (0..9)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "digito, esperado",
    [
        (0, (1, 0)),
        (1, (0, 1)),
        (2, (1, 0)),
        (3, (0, 1)),
        (4, (1, 0)),
        (5, (0, 1)),
        (6, (1, 0)),
        (7, (0, 1)),
        (8, (1, 0)),
        (9, (0, 1)),
    ],
)
def test_r1_cada_digito_de_zero_a_nove(digito, esperado):
    assert even_odd_count(digito) == esperado


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno: tupla com dois inteiros
# ---------------------------------------------------------------------------

def test_r1_retorno_e_tupla():
    resultado = even_odd_count(123)
    assert isinstance(resultado, tuple)


def test_r1_retorno_tem_exatamente_dois_elementos():
    assert len(even_odd_count(123)) == 2


def test_r1_retorno_elementos_sao_inteiros():
    par, impar = even_odd_count(123)
    assert isinstance(par, int)
    assert isinstance(impar, int)


def test_r1_soma_das_contagens_igual_numero_de_digitos():
    par, impar = even_odd_count(9081726354)
    assert par + impar == len("9081726354")


# ---------------------------------------------------------------------------
# R1 - Entradas não inteiras / inválidas (comportamento atual: exceção)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        even_odd_count(None)


def test_r1_entrada_string_levanta_type_error():
    # abs() não aceita str, então a exceção ocorre antes do laço
    with pytest.raises(TypeError):
        even_odd_count("123")


def test_r1_entrada_float_levanta_type_error():
    # str(abs(1.5)) == "1.5" e int(".") falha no laço
    with pytest.raises(ValueError):
        even_odd_count(1.5)
