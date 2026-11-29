import pytest

from alvo import below_threshold


# ---------------------------------------------------------------------------
# R1 — Retorna True se TODOS os números da lista forem estritamente menores
#      que o threshold t; caso contrário, retorna False.
# ---------------------------------------------------------------------------


def test_r1_exemplo_docstring_true():
    # Exemplo 1 da docstring
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_false():
    # Exemplo 2 da docstring
    assert below_threshold([1, 20, 4, 10], 5) is False


# Caminho: laço percorre todos os elementos sem encontrar e >= t -> return True
def test_r1_todos_abaixo_retorna_true():
    assert below_threshold([1, 2, 3], 4) is True


# Caminho: primeiro elemento já é >= t -> return False imediatamente
def test_r1_primeiro_elemento_viola_retorna_false():
    assert below_threshold([10, 1, 2], 5) is False


# Caminho: último elemento é o que viola -> return False
def test_r1_ultimo_elemento_viola_retorna_false():
    assert below_threshold([1, 2, 10], 5) is False


# Caminho: elemento do meio viola -> return False
def test_r1_elemento_do_meio_viola_retorna_false():
    assert below_threshold([1, 10, 2], 5) is False


# Caminho: múltiplos elementos violam -> retorna False no primeiro encontrado
def test_r1_multiplos_violam_retorna_false():
    assert below_threshold([10, 20, 30], 5) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite do comparador `e >= t`
# ---------------------------------------------------------------------------


# Limite: e == t (fronteira exata) -> condição `e >= t` é verdadeira -> False
def test_r1_limite_elemento_igual_ao_threshold_retorna_false():
    assert below_threshold([5], 5) is False


# Limite: e == t - 1 (imediatamente abaixo) -> condição falsa -> True
def test_r1_limite_elemento_um_abaixo_do_threshold_retorna_true():
    assert below_threshold([4], 5) is True


# Limite: e == t + 1 (imediatamente acima) -> False
def test_r1_limite_elemento_um_acima_do_threshold_retorna_false():
    assert below_threshold([6], 5) is False


# Limite: igualdade no meio da lista com demais elementos abaixo
def test_r1_limite_igual_no_meio_retorna_false():
    assert below_threshold([1, 5, 1], 5) is False


# Limite: todos os elementos iguais ao threshold
def test_r1_limite_todos_iguais_ao_threshold_retorna_false():
    assert below_threshold([3, 3, 3], 3) is False


# ---------------------------------------------------------------------------
# R1 — Casos de borda de estrutura (lista vazia, unitária, negativos, zero)
# ---------------------------------------------------------------------------


# Caminho: laço não executa (lista vazia) -> return True (vacuamente verdadeiro)
def test_r1_lista_vazia_retorna_true():
    assert below_threshold([], 5) is True


# Caminho: lista vazia independe do valor de t
def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -100) is True


# Lista com um único elemento abaixo do threshold
def test_r1_lista_unitaria_abaixo_retorna_true():
    assert below_threshold([0], 1) is True


# Lista com um único elemento igual ao threshold
def test_r1_lista_unitaria_igual_retorna_false():
    assert below_threshold([1], 1) is False


# Threshold negativo com elementos negativos menores
def test_r1_threshold_negativo_elementos_menores_retorna_true():
    assert below_threshold([-5, -10], -2) is True


# Threshold negativo com elemento igual -> False
def test_r1_threshold_negativo_elemento_igual_retorna_false():
    assert below_threshold([-2], -2) is False


# Threshold zero com elementos negativos -> True
def test_r1_threshold_zero_elementos_negativos_retorna_true():
    assert below_threshold([-1, -2, -3], 0) is True


# Threshold zero com zero na lista -> False (0 >= 0)
def test_r1_threshold_zero_com_zero_retorna_false():
    assert below_threshold([0], 0) is False


# Elementos negativos e positivos misturados, violação por positivo
def test_r1_mistura_negativos_positivos_violacao_retorna_false():
    assert below_threshold([-1, 3, -2], 2) is False


# Elementos negativos e positivos misturados, todos abaixo
def test_r1_mistura_negativos_positivos_todos_abaixo_retorna_true():
    assert below_threshold([-1, 1, -2], 2) is True


# ---------------------------------------------------------------------------
# R1 — Tipos e entradas não numéricas: o código não valida, usa `>=` direto
# ---------------------------------------------------------------------------


# Elementos float comparados com int threshold
def test_r1_float_abaixo_do_threshold_retorna_true():
    assert below_threshold([1.5, 2.5], 3) is True


# Float exatamente igual ao threshold int -> False
def test_r1_float_igual_ao_threshold_retorna_false():
    assert below_threshold([3.0], 3) is False


# Threshold float aceito pelo código (anotação é apenas indicativa)
def test_r1_threshold_float_aceito_retorna_true():
    assert below_threshold([1, 2], 2.5) is True


# Lista de tuplas com comparação >= válida em Python 3 (tuplas comparáveis)
def test_r1_tuplas_comparaveis_com_threshold_tupla_retorna_true():
    assert below_threshold([(0, 1), (0, 2)], (1, 0)) is True


# Lista com None: comparação None >= int levanta TypeError no código atual
def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, None], 5)


# Threshold None: comparação int >= None levanta TypeError
def test_r1_threshold_none_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)


# Lista não iterável (int): laço `for` levanta TypeError
def test_r1_lista_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold(10, 5)


# String como lista: itera caracteres, comparação str >= int levanta TypeError
def test_r1_string_como_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold("abc", 5)


# Lista de strings com threshold str: comparação lexicográfica
def test_r1_strings_com_threshold_str_comparacao_lexicografica():
    assert below_threshold(["a", "b"], "z") is True
    assert below_threshold(["a", "z"], "z") is False


# Ordem dos elementos não altera o resultado (apenas presença de violação)
def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert below_threshold([1, 2, 10], 5) is False
    assert below_threshold([10, 2, 1], 5) is False
    assert below_threshold([2, 10, 1], 5) is False


# Lista com duplicados abaixo do threshold -> True
def test_r1_duplicados_abaixo_do_threshold_retorna_true():
    assert below_threshold([1, 1, 1, 1], 2) is True


# Valores grandes (inteiros arbitrários do Python) continuam corretos
def test_r1_inteiros_grandes_comparacao_correta():
    grande = 10**30
    assert below_threshold([grande - 1], grande) is True
    assert below_threshold([grande], grande) is False


# Retorno é exatamente o booleano True/False (não truthy/falsy genérico)
def test_r1_retorno_e_booleano_exato():
    assert type(below_threshold([1], 2)) is bool
    assert type(below_threshold([3], 2)) is bool
    assert type(below_threshold([], 2)) is bool
