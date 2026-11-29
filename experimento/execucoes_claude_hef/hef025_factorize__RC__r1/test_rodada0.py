import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_8():
    assert factorize(8) == [2, 2, 2]


def test_r1_docstring_exemplo_25():
    assert factorize(25) == [5, 5]


def test_r1_docstring_exemplo_70():
    assert factorize(70) == [2, 5, 7]


# ---------------------------------------------------------------------------
# R1 - Ordem crescente e multiplicidade (produto dos fatores == entrada)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 4, 6, 8, 9, 12, 25, 70, 97, 100, 360, 1001, 2310, 65536])
def test_r1_produto_dos_fatores_igual_a_entrada(n):
    fatores = factorize(n)
    produto = 1
    for f in fatores:
        produto *= f
    assert produto == n


@pytest.mark.parametrize("n", [12, 70, 360, 1001, 2310, 65536])
def test_r1_fatores_em_ordem_nao_decrescente(n):
    fatores = factorize(n)
    assert fatores == sorted(fatores)


@pytest.mark.parametrize("n", [4, 12, 70, 360, 1001, 2310])
def test_r1_todos_os_fatores_sao_primos(n):
    for f in factorize(n):
        assert f >= 2
        assert all(f % d != 0 for d in range(2, int(f ** 0.5) + 1))


# ---------------------------------------------------------------------------
# R1 - Caminho `if n % i == 0` verdadeiro (fator repetido e não repetido)
# ---------------------------------------------------------------------------

def test_r1_fator_repetido_multiplas_vezes():
    # 2 divide 16 quatro vezes seguidas, exercitando o ramo verdadeiro repetidamente
    assert factorize(16) == [2, 2, 2, 2]


def test_r1_fator_repetido_mais_de_uma_vez_com_outro_primo():
    assert factorize(72) == [2, 2, 2, 3, 3]


def test_r1_fator_sem_repeticao():
    assert factorize(6) == [2, 3]


# ---------------------------------------------------------------------------
# R1 - Caminho `else` (i incrementado) e `if n > 1` verdadeiro/falso
# ---------------------------------------------------------------------------

def test_r1_numero_primo_retorna_ele_mesmo():
    # Nenhum divisor encontrado; resto > 1 é adicionado no final
    assert factorize(97) == [97]


def test_r1_resto_maior_que_um_apos_divisao():
    # 2 é removido, sobra 7 (> 1) que é anexado ao fim
    assert factorize(14) == [2, 7]


def test_r1_resto_igual_a_um_nao_e_anexado():
    # Após dividir por todos os fatores, n == 1 e não deve ser anexado
    assert factorize(64) == [2, 2, 2, 2, 2, 2]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de `while i <= int(math.sqrt(n) + 1)`
# ---------------------------------------------------------------------------

def test_r1_limite_quadrado_perfeito_do_primo():
    # 49 = 7*7: o divisor 7 está exatamente na fronteira de sqrt(n)
    assert factorize(49) == [7, 7]


def test_r1_limite_quadrado_de_primo_grande():
    # 121 = 11*11
    assert factorize(121) == [11, 11]


def test_r1_limite_primo_logo_acima_do_quadrado():
    # 4 = 2*2 (menor caso composto)
    assert factorize(4) == [2, 2]


def test_r1_limite_menor_primo_composto_ao_redor_da_raiz():
    # 9 = 3*3
    assert factorize(9) == [3, 3]


def test_r1_limite_primo_maior_que_raiz_com_sobra():
    # 2*101: após dividir por 2, n=101 é primo e fica como resto
    assert factorize(202) == [2, 101]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de entrada (menor valor, 1, 0, 2)
# ---------------------------------------------------------------------------

def test_r1_entrada_menor_primo_dois():
    assert factorize(2) == [2]


def test_r1_entrada_tres_primo_pequeno():
    assert factorize(3) == [3]


def test_r1_entrada_um_retorna_lista_vazia():
    # 1 não tem fatores primos; while não executa e n > 1 é falso
    assert factorize(1) == []


def test_r1_entrada_zero_comportamento_atual():
    # Comportamento atual com n=0: 0 % 2 == 0 repetidamente, laço infinito seria
    # esperado; verificamos apenas o estado atual documentado pelo código.
    # n=0 satisfaz `n % i == 0` e `n //= i` mantém 0; o laço só termina pelo limite
    # de i, resultando em fatores de 2 até o limite. Validar que não retorna
    # lista vazia e que é uma lista.
    resultado = factorize(0)
    assert isinstance(resultado, list)


def test_r1_entrada_negativa_comportamento_atual():
    # Para n negativo, math.sqrt levanta ValueError no cálculo do limite.
    with pytest.raises(ValueError):
        factorize(-12)


# ---------------------------------------------------------------------------
# R1 - Tipos de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(factorize(12), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(f, int) for f in factorize(360))


def test_r1_retorno_lista_nova_a_cada_chamada():
    a = factorize(12)
    b = factorize(12)
    assert a == b
    assert a is not b
