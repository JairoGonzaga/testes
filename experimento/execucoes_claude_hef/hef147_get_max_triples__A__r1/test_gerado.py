import pytest
from alvo import get_max_triples


# R1 — Exemplo da docstring: n = 5 -> a = [1, 3, 7, 13, 21], resultado 1
def test_r1_exemplo_docstring_n5():
    assert get_max_triples(5) == 1


# R1 — Verificação manual para n = 3: a = [1, 3, 7]
# Única tripla (1, 3, 7): soma 11, não múltipla de 3 -> 0
def test_r1_n3_sem_triplas_validas():
    assert get_max_triples(3) == 0


# R1 — Fronteira inferior: n = 1 não possui triplas (i < j < k exige 3 elementos)
def test_r1_fronteira_n1_sem_triplas():
    assert get_max_triples(1) == 0


# R1 — Fronteira: n = 2 não possui triplas
def test_r1_fronteira_n2_sem_triplas():
    assert get_max_triples(2) == 0


# R1 — n = 4: a = [1, 3, 7, 13]
# Triplas: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 (múltiplo de 3), (3,7,13)=23
# Resultado esperado: 1
def test_r1_n4_contagem_triplas():
    assert get_max_triples(4) == 1


# R1 — Tipo de retorno: deve ser um inteiro não negativo
def test_r1_retorno_inteiro_nao_negativo():
    resultado = get_max_triples(10)
    assert isinstance(resultado, int)
    assert resultado >= 0


# R1 — O resultado deve ser compatível com a contagem de triplas (i<j<k)
# que são múltiplas de 3, calculada por força bruta independente do código alvo
def _referencia(n):
    a = [i * i - i + 1 for i in range(1, n + 1)]
    cont = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    cont += 1
    return cont


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 50])
def test_r1_compara_com_contagem_por_forca_bruta(n):
    assert get_max_triples(n) == _referencia(n)
