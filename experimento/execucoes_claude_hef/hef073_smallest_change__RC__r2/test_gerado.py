import pytest
from alvo import smallest_change


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento de referência)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_oito_elementos():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_sete_elementos():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço e da comparação `arr[i] != arr[n - i - 1]`
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # len//2 == 0: laço não executa
    assert smallest_change([]) == 0


def test_r1_um_elemento_retorna_zero():
    # len//2 == 0: laço não executa
    assert smallest_change([7]) == 0


def test_r1_dois_elementos_iguais_retorna_zero():
    # len//2 == 1, comparação verdadeira (igual) -> sem incremento
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    # len//2 == 1, comparação verdadeira (diferente) -> incrementa
    assert smallest_change([5, 6]) == 1


def test_r1_tres_elementos_palindromo_retorna_zero():
    # len//2 == 1, única comparação iguais
    assert smallest_change([4, 9, 4]) == 0


def test_r1_tres_elementos_nao_palindromo_retorna_um():
    # len//2 == 1, única comparação diferentes
    assert smallest_change([4, 9, 5]) == 1


def test_r1_quatro_elementos_todos_pares_iguais_retorna_zero():
    assert smallest_change([1, 2, 2, 1]) == 0


def test_r1_quatro_elementos_um_par_diferente_retorna_um():
    # apenas i=0 diverge; i=1 (2 vs 2) igual
    assert smallest_change([1, 2, 2, 3]) == 1


def test_r1_quatro_elementos_ambos_pares_diferentes_retorna_dois():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_quatro_elementos_apenas_segundo_par_diferente_retorna_um():
    # i=0 (1 vs 1) igual; i=1 (2 vs 3) diferente
    assert smallest_change([1, 2, 3, 1]) == 1


def test_r1_cinco_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_r1_cinco_elementos_um_par_diferente_retorna_um():
    # n//2 == 2; i=0 (1 vs 1) igual; i=1 (2 vs 5) diferente
    assert smallest_change([1, 2, 3, 5, 1]) == 1


def test_r1_cinco_elementos_meio_nao_conta():
    # elemento central (índice 2) não entra na comparação
    assert smallest_change([1, 2, 99, 2, 1]) == 0


def test_r1_cinco_elementos_todos_pares_diferentes_retorna_dois():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


def test_r1_seis_elementos_todos_diferentes_retorna_tres():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_r1_seis_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 2, 3, 3, 2, 1]) == 0


def test_r1_oito_elementos_exemplo_quatro_mudancas():
    # reafirma o exemplo da docstring com variação de valores
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação (igualdade vs. diferença)
# ---------------------------------------------------------------------------

def test_r1_limite_valores_quase_iguais_contam_como_diferentes():
    # diferença mínima de 1 deve ser detectada
    assert smallest_change([10, 11]) == 1


def test_r1_limite_negativos_iguais_retorna_zero():
    assert smallest_change([-3, -3]) == 0


def test_r1_limite_negativos_diferentes_retorna_um():
    assert smallest_change([-3, -4]) == 1


def test_r1_limite_zero_e_zero_iguais():
    assert smallest_change([0, 0]) == 0


def test_r1_limite_zero_e_um_diferentes():
    assert smallest_change([0, 1]) == 1


def test_r1_limite_valores_grandes_iguais():
    assert smallest_change([10**9, 10**9]) == 0


def test_r1_limite_valores_grandes_diferentes():
    assert smallest_change([10**9, 10**9 + 1]) == 1


# ---------------------------------------------------------------------------
# R1 — Tipos de elementos (comparação via != do Python)
# ---------------------------------------------------------------------------

def test_r1_elementos_string_palindromo_retorna_zero():
    assert smallest_change(["a", "b", "a"]) == 0


def test_r1_elementos_string_nao_palindromo_retorna_um():
    assert smallest_change(["a", "b", "c"]) == 1


def test_r1_elementos_mistos_int_e_float_iguais_retorna_zero():
    # 1 == 1.0 em Python: comparação considera igual
    assert smallest_change([1, 2, 1.0]) == 0


def test_r1_elementos_none_iguais_retorna_zero():
    assert smallest_change([None, 1, None]) == 0


def test_r1_elementos_none_e_zero_diferentes_retorna_um():
    assert smallest_change([None, 1, 0]) == 1


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # len(None) falha antes de qualquer comparação
    with pytest.raises(TypeError):
        smallest_change(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(42)


def test_r1_entrada_string_nao_levanta_erro_e_compara_caracteres():
    # str é sequência: comportamento atual compara caracteres
    assert smallest_change("abba") == 0
    assert smallest_change("abca") == 1
