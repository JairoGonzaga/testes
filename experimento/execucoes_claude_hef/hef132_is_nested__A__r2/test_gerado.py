import pytest
from alvo import is_nested


# R1 — Exemplos da docstring (casos positivos e negativos)

@pytest.mark.parametrize("entrada", [
    "[[]]",        # exemplo da docstring
    "[[][]]",      # exemplo da docstring
    "[[]][[",      # exemplo da docstring: subsequência válida "[[]]" contém aninhamento
])
def test_r1_retorna_true_quando_existe_subsequencia_valida_aninhada(entrada):
    assert is_nested(entrada) is True


@pytest.mark.parametrize("entrada", [
    "[]]]]]]][[[[[]",  # exemplo da docstring
    "[][]",            # exemplo da docstring
    "[]",              # exemplo da docstring
])
def test_r1_retorna_false_quando_nao_existe_subsequencia_valida_aninhada(entrada):
    assert is_nested(entrada) is False


# R1 — Valores-limite

def test_r1_string_vazia_retorna_false():
    # Sem colchetes não há subsequência válida com aninhamento
    assert is_nested("") is False


def test_r1_um_unico_colchete_retorna_false():
    assert is_nested("[") is False
    assert is_nested("]") is False


def test_r1_par_simples_sem_aninhamento_retorna_false():
    assert is_nested("[]") is False


def test_r1_par_aninhado_minimo_retorna_true():
    # menor entrada que contém subsequência válida com aninhamento
    assert is_nested("[[]]") is True


def test_r1_aninhamento_sem_fechamento_externo_valido_retorna_true():
    # subsequência "[[]]" existe mesmo com colchetes extras à frente
    assert is_nested("[[]]]") is True


def test_r1_apenas_aberturas_retorna_false():
    assert is_nested("[[[[") is False


def test_r1_apenas_fechamentos_retorna_false():
    assert is_nested("]]]]") is False


def test_r1_fechamentos_antes_de_aberturas_retorna_false():
    # nenhuma subsequência válida com aninhamento pode começar com ']'
    assert is_nested("]][[") is False


def test_r1_aninhamento_apos_pares_independentes_retorna_true():
    # "[][[]]" contém "[[]]" como subsequência válida aninhada
    assert is_nested("[][[]]") is True


def test_r1_pares_independentes_longos_retorna_false():
    assert is_nested("[][][][]") is False
