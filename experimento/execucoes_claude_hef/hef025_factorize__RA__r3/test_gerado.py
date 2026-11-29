import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_8():
    assert factorize(8) == [2, 2, 2]


def test_r1_docstring_exemplo_25():
    assert factorize(25) == [5, 5]


def test_r1_docstring_exemplo_70():
    assert factorize(70) == [2, 5, 7]


# ---------------------------------------------------------------------------
# R1 — Ordem crescente e multiplicidade (produto dos fatores == entrada)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 4, 6, 8, 12, 25, 70, 97, 360, 1001, 2310, 65536])
def test_r1_produto_dos_fatores_igual_entrada(n):
    fatores = factorize(n)
    produto = 1
    for f in fatores:
        produto *= f
    assert produto == n


@pytest.mark.parametrize("n", [4, 12, 70, 360, 1001, 2310])
def test_r1_fatores_em_ordem_crescente(n):
    fatores = factorize(n)
    assert fatores == sorted(fatores)


@pytest.mark.parametrize("n", [4, 12, 70, 360, 1001, 2310])
def test_r1_todos_os_fatores_sao_primos(n):
    for f in factorize(n):
        assert f >= 2
        assert all(f % d != 0 for d in range(2, int(f ** 0.5) + 1))


# ---------------------------------------------------------------------------
# Caminho: laço while — condição de parada em i <= int(sqrt(n) + 1)
# ---------------------------------------------------------------------------

def test_r1_laco_nao_executa_para_n_menor_que_2():
    # i=2 já não satisfaz i <= int(sqrt(1)+1)=2? 2<=2 é True, então o laço roda,
    # mas 1 % 2 != 0; i avança até parar e n>1 é falso -> lista vazia.
    assert factorize(1) == []


def test_r1_limite_inferior_n_igual_2_primo():
    # 2 é primo: o laço encontra 2 % 2 == 0, divide e n vira 1.
    assert factorize(2) == [2]


def test_r1_limite_n_igual_3_primo_resto_no_final():
    # 3 não é divisível por 2; i avança para 3 > int(sqrt(3)+1)=2, sai do laço
    # e o resto n=3 é anexado.
    assert factorize(3) == [3]


def test_r1_limite_quadrado_perfeito_4():
    assert factorize(4) == [2, 2]


def test_r1_limite_quadrado_de_primo_9():
    assert factorize(9) == [3, 3]


def test_r1_limite_quadrado_de_primo_49():
    assert factorize(49) == [7, 7]


def test_r1_primo_grande_retorna_ele_mesmo():
    assert factorize(97) == [97]


def test_r1_primo_grande_101():
    assert factorize(101) == [101]


# ---------------------------------------------------------------------------
# Caminho: if n % i == 0 (verdadeiro -> append e divide; falso -> i += 1)
# ---------------------------------------------------------------------------

def test_r1_ramo_divisivel_repete_fator_varias_vezes():
    assert factorize(8) == [2, 2, 2]


def test_r1_ramo_nao_divisivel_avanca_para_proximo_candidato():
    # 15 não é divisível por 2, mas é por 3 e por 5.
    assert factorize(15) == [3, 5]


def test_r1_fator_primo_aparece_uma_unica_vez():
    assert factorize(6) == [2, 3]


def test_r1_fator_potencia_alta_de_primo_impar():
    assert factorize(27) == [3, 3, 3]


def test_r1_fator_potencia_de_2_grande():
    assert factorize(1024) == [2] * 10


# ---------------------------------------------------------------------------
# Caminho: if n > 1 (verdadeiro -> anexa resto; falso -> não anexa)
# ---------------------------------------------------------------------------

def test_r1_resto_maior_que_1_e_anexado_no_final():
    # 2 * 97 = 194: 2 é extraído, resto 97 é anexado.
    assert factorize(194) == [2, 97]


def test_r1_resto_igual_a_1_nao_e_anexado():
    # 12 = 2*2*3, após extrair tudo n vira 1 e não é anexado.
    assert factorize(12) == [2, 2, 3]


def test_r1_n_totalmente_fatorado_sem_resto():
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


# ---------------------------------------------------------------------------
# Limites do retorno e de valores grandes
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(factorize(70), list)


def test_r1_retorno_vazio_para_1():
    assert factorize(1) == []


def test_r1_valor_grande_composto():
    assert factorize(2310) == [2, 3, 5, 7, 11]


def test_r1_valor_grande_com_potencias():
    assert factorize(65536) == [2] * 16


def test_r1_produto_de_primos_repetidos():
    assert factorize(1001) == [7, 11, 13]


# ---------------------------------------------------------------------------
# Entradas inválidas / não tratadas explicitamente pelas regras
# (fixa o comportamento atual: 0 e negativos causam laço/resultado específico)
# ---------------------------------------------------------------------------

def test_r1_entrada_zero_comportamento_atual():
    # n=0: sqrt(0)+1=1 -> int=1; i=2 > 1, laço não executa; n>1 falso -> [].
    assert factorize(0) == []


def test_r1_entrada_negativa_comportamento_atual():
    # n=-5: int(sqrt(-5)) lança ValueError ao calcular math.sqrt de negativo.
    with pytest.raises(ValueError):
        factorize(-5)
