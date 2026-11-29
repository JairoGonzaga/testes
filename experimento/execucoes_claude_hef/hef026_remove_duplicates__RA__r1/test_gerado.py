import pytest
from alvo import remove_duplicates


# R1 — Remove todos os elementos que ocorrem mais de uma vez,
# preservando a ordem original da entrada.


def test_r1_exemplo_da_docstring():
    # Caso documentado na docstring: 2 aparece duas vezes e é removido.
    assert remove_duplicates([1, 2, 3, 2, 4]) == [1, 3, 4]


def test_r1_lista_vazia():
    # Caminho: laço e list comprehension sobre entrada vazia.
    assert remove_duplicates([]) == []


def test_r1_um_unico_elemento():
    # Contagem = 1 (limite inferior de "ocorre uma vez"): mantido.
    assert remove_duplicates([7]) == [7]


def test_r1_sem_duplicatas_mantem_tudo_e_ordem():
    # Todos com contagem 1: nada é removido, ordem preservada.
    assert remove_duplicates([5, 1, 4, 2, 3]) == [5, 1, 4, 2, 3]


def test_r1_todos_iguais_remove_tudo():
    # Contagem = n > 1 para o único valor: tudo removido.
    assert remove_duplicates([3, 3, 3]) == []


def test_r1_dois_elementos_iguais_removidos():
    # Limite: contagem exatamente 2 (> 1) é removida.
    assert remove_duplicates([4, 4]) == []


def test_r1_contagem_dois_e_um_na_fronteira():
    # Limite c[n] <= 1: contagem 1 mantida, contagem 2 removida, lado a lado.
    assert remove_duplicates([1, 2, 2]) == [1]


def test_r1_duplicata_apenas_no_inicio():
    assert remove_duplicates([9, 9, 1, 2]) == [1, 2]


def test_r1_duplicata_apenas_no_fim():
    assert remove_duplicates([1, 2, 1]) == [2]


def test_r1_duplicata_no_meio_preserva_ordem_relativa():
    assert remove_duplicates([10, 20, 30, 20, 40, 50]) == [10, 30, 40, 50]


def test_r1_varias_duplicatas_distintas():
    assert remove_duplicates([1, 1, 2, 3, 3, 4, 5, 5]) == [2, 4]


def test_r1_negativos_e_zero():
    # Inteiros negativos e zero são tratados como quaisquer outros valores.
    assert remove_duplicates([-1, 0, -1, 0, 2]) == [2]


def test_r1_negativos_unicos_mantidos():
    assert remove_duplicates([-5, -3, 0, 4]) == [-5, -3, 0, 4]


def test_r1_valores_grandes():
    big = 10**12
    assert remove_duplicates([big, 1, big, -big]) == [1, -big]


def test_r1_ordem_depende_da_primeira_ocorrencia_nao_removida():
    # Elementos únicos conservam sua posição original em relação aos demais.
    assert remove_duplicates([8, 6, 7, 6, 5, 8, 9]) == [7, 5, 9]


def test_r1_nao_modifica_lista_original():
    # Comportamento atual: a entrada não é alterada in-place.
    entrada = [1, 2, 3, 2, 4]
    remove_duplicates(entrada)
    assert entrada == [1, 2, 3, 2, 4]


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = remove_duplicates(entrada)
    assert resultado == [1, 2, 3]
    assert resultado is not entrada


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([1, 2, 3, 2, 4], [1, 3, 4]),
        ([], []),
        ([7], [7]),
        ([3, 3, 3], []),
        ([1, 2, 2], [1]),
        ([9, 9, 1, 2], [1, 2]),
        ([1, 2, 1], [2]),
    ],
)
def test_r1_parametrizado_casos_representativos(entrada, esperado):
    assert remove_duplicates(entrada) == esperado


# Entradas inválidas: o código atual não valida tipos. Fixamos o
# comportamento observado (não há exceção para tipos não inteiros
# hashables que o Counter aceita).


def test_r1_entrada_com_tipos_hashaveis_nao_inteiros():
    # Counter aceita qualquer hashable; a lógica continua valendo.
    assert remove_duplicates(["a", "b", "a"]) == ["b"]


def test_r1_entrada_nao_lista_tupla_funciona_como_iteravel():
    # Comportamento atual com tupla: a list comprehension aceita iteráveis.
    assert remove_duplicates((1, 2, 2, 3)) == [1, 3]


def test_r1_entrada_none_levanta_erro():
    # Counter(None) lança TypeError: comportamento atual fixado.
    with pytest.raises(TypeError):
        remove_duplicates(None)
