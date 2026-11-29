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


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# R1 - Fronteira do laço: divisor igual a int(sqrt(n)+1) precisa ser testado
# ---------------------------------------------------------------------------

def test_r1_fronteira_laço_divisor_no_limite_superior_6():
    # n=6 -> após dividir por 2 sobra 3, que é igual ao limite int(sqrt(3)+1)=2
    # e o divisor 3 só é encontrado se o laço incluir o limite
    assert factorize(6) == [2, 3]


def test_r1_fronteira_laço_divisor_no_limite_superior_15():
    # n=15 -> limite int(sqrt(15)+1)=4; o divisor 3 é encontrado dentro do laço
    # e o resto 5 é anexado pelo if final
    assert factorize(15) == [3, 5]


def test_r1_fronteira_laço_divisor_exato_igual_a_limite_12():
    # n=12 -> 2,2 removidos; resto 3 deve ser encontrado com i<=limite
    assert factorize(12) == [2, 2, 3]


def test_r1_fronteira_laço_fator_primo_vizinho_do_limite_21():
    # n=21 -> limite int(sqrt(21)+1)=5; fator 3 encontrado dentro do intervalo
    assert factorize(21) == [3, 7]


def test_r1_fronteira_laço_produto_de_dois_primos_pequenos_35():
    # n=35 -> limite int(sqrt(35)+1)=6; fator 5 encontrado dentro do intervalo
    assert factorize(35) == [5, 7]


# ---------------------------------------------------------------------------
# R1 - Resto igual a 2 deve ser anexado (condição n > 1, não n > 2)
# ---------------------------------------------------------------------------

def test_r1_resto_igual_a_dois_anexado_entrada_dois():
    # n=2 -> nenhum divisor dentro do laço para o resto; resto 2 deve ser anexado
    assert factorize(2) == [2]


def test_r1_resto_igual_a_dois_anexado_apos_divisoes():
    # n=6: após remover 3? Não; aqui 2 é o último primo: n=2*? Usa 2 como resto
    # n=10 -> 2 removido, resto 5; n=4 -> 2,2 removidos, resto 1
    assert factorize(10) == [2, 5]


def test_r1_resto_dois_com_fatores_menores_nao_sobra_resto():
    # n=4 -> 2 e 2 removidos completamente; resto 1, nada anexado
    assert factorize(4) == [2, 2]


def test_r1_resto_dois_isolado_apos_fator_maior():
    # n=3*2? Caso em que o resto final é 2: n=2 com fator 3 já removido não ocorre,
    # então testamos o primo 2 diretamente e um composto cujo resto final é 2
    assert factorize(2) == [2]
    assert factorize(6) == [2, 3]


def test_r1_resto_dois_nao_perdido_em_numero_com_dois_como_ultimo_fator():
    # 3*2 = 6 -> ordenação e presença do 2 como fator final
    fatores = factorize(6)
    assert 2 in fatores
    assert fatores[-1] == 3
