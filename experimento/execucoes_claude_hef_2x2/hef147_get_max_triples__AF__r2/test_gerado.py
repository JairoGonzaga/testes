import pytest
from alvo import get_max_triples


# R1 — Exemplo da especificação: n = 5 -> 1 (única tripla válida (1, 7, 13))
def test_r1_exemplo_n5_retorna_1():
    assert get_max_triples(5) == 1


# R1 — Verificação manual dos valores de a para n pequenos
# a[i] = i*i - i + 1 para i = 1..n
# n = 1: a = [1]                       -> nenhuma tripla possível
def test_r1_n1_nenhuma_tripla_retorna_0():
    assert get_max_triples(1) == 0


# n = 2: a = [1, 3]                    -> menos de 3 elementos, sem triplas
def test_r1_n2_menos_de_tres_elementos_retorna_0():
    assert get_max_triples(2) == 0


# n = 3: a = [1, 3, 7]                 -> soma 11, não múltiplo de 3
def test_r1_n3_soma_nao_multipla_de_3_retorna_0():
    assert get_max_triples(3) == 0


# n = 4: a = [1, 3, 7, 13]             -> triplas: (1,3,7)=11, (1,3,13)=17,
#                                         (1,7,13)=21 ✔, (3,7,13)=23 -> 1 válida
def test_r1_n4_retorna_1():
    assert get_max_triples(4) == 1


# R1 — Valores maiores (contagem consistente com a regra de módulo 3)
# Os valores de a módulo 3 seguem o padrão cíclico de i*i - i + 1 (mod 3),
# portanto a quantidade de triplas válidas cresce com n e é sempre não negativa.
@pytest.mark.parametrize("n", [5, 6, 7, 8, 10, 20, 50, 100])
def test_r1_resultado_inteiro_nao_negativo(n):
    resultado = get_max_triples(n)
    assert isinstance(resultado, int)
    assert resultado >= 0


# R1 — Monotonicidade: aumentar n não pode reduzir o número de triplas,
# pois o array apenas ganha novos elementos no fim (i < j < k preservado).
@pytest.mark.parametrize("n", [5, 10, 20, 50])
def test_r1_crescimento_monotono_em_n(n):
    assert get_max_triples(n + 1) >= get_max_triples(n)


# R1 — Verificação por força bruta para alguns valores pequenos,
# calculando a regra diretamente a partir da definição de a[i].
def _forca_bruta(n):
    a = [i * i - i + 1 for i in range(1, n + 1)]
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1
    return count


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_compara_com_forca_bruta(n):
    assert get_max_triples(n) == _forca_bruta(n)
