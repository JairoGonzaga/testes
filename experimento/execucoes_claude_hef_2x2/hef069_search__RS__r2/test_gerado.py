import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 — Retorna o maior inteiro > 0 cuja frequência >= ao próprio valor.
#       Se nenhum existir, retorna -1.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3_sem_candidato_retorna_menos_um():
    assert search([5, 5, 4, 4, 4]) == -1


# Caminho: nenhum elemento satisfaz a condição -> -1
def test_r1_nenhum_valor_satisfaz_retorna_menos_um():
    assert search([2, 3, 3]) == -1


# Caminho: lista com um único elemento
def test_r1_lista_unitaria_valor_1_retorna_1():
    # frq[1] == 1 >= 1
    assert search([1]) == 1


def test_r1_lista_unitaria_valor_2_retorna_menos_um():
    # frq[2] == 0 < 2
    assert search([2]) == -1


def test_r1_lista_unitaria_valor_maior_retorna_menos_um():
    assert search([7]) == -1


# Caminho: várias ocorrências de 1 -> 1 é candidato
def test_r1_somente_um_com_frequencia_suficiente():
    assert search([1, 1]) == 1


# Limite inferior da frequência: frequência exatamente igual ao valor (>=)
def test_r1_frequencia_igual_ao_valor_e_aceita():
    # 2 aparece exatamente 2 vezes -> aceito
    assert search([2, 2]) == 2


def test_r1_frequencia_uma_abaixo_do_valor_e_rejeitada():
    # 3 aparece 2 vezes (< 3) -> rejeitado
    assert search([3, 3]) == -1


def test_r1_frequencia_uma_acima_do_valor_e_aceita():
    # 2 aparece 3 vezes (>= 2) -> aceito
    assert search([2, 2, 2]) == 2


# Retorna o MAIOR candidato (ordem de varredura crescente, último sobrescreve)
def test_r1_retorna_o_maior_candidato_entre_varios():
    # 1, 2 e 3 são candidatos; o maior é 3
    assert search([1, 2, 2, 3, 3, 3]) == 3


def test_r1_maior_candidato_mesmo_com_menores_antes_na_lista():
    assert search([3, 3, 3, 2, 2, 1]) == 3


def test_r1_candidatos_com_lacunas_retorna_o_maior():
    # 1 e 4 são candidatos (4 aparece 4 vezes); 2 e 3 não
    assert search([1, 4, 4, 4, 4]) == 4


# Ordem da lista não altera o resultado
def test_r1_ordem_da_lista_nao_altera_resultado():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == search([4, 4, 4, 3, 3, 3, 2, 2, 1])


# Duplicatas de um valor não-candidato não geram falso positivo
def test_r1_valor_grande_com_muitas_repeticoes_insuficientes():
    # 5 aparece 4 vezes (< 5) -> não é candidato
    assert search([5, 5, 5, 5]) == -1


# Valor com frequência exatamente igual a ele, cercado por valores que não servem
def test_r1_candidato_isolado_no_meio_de_nao_candidatos():
    assert search([9, 2, 2, 7, 7, 7, 7, 7, 7, 7, 8]) == 2


# Frequência zero para valores intermediários (lacunas em frq) não quebra o laço
def test_r1_lacuna_entre_valores_nao_quebra_varredura():
    # 1 é candidato; 2 e 3 ausentes; 4 não tem frequência suficiente
    assert search([1, 4, 4, 4]) == 1


# Valores repetidos em grande quantidade para um único inteiro
def test_r1_grande_quantidade_de_ocorrencias_de_um():
    assert search([1] * 1000) == 1


def test_r1_grande_quantidade_com_candidato_maior():
    lst = [10] * 10 + [1] * 50
    assert search(lst) == 10


# Lista com todos os elementos iguais a um valor > len(lst): nenhum candidato
def test_r1_todos_iguais_valor_maior_que_tamanho_retorna_menos_um():
    assert search([6, 6, 6]) == -1


# Lista com todos os elementos iguais e frequência igual ao valor
def test_r1_todos_iguais_frequencia_igual_ao_valor():
    assert search([3, 3, 3]) == 3


# Entradas inválidas: lista vazia (max() levanta ValueError)
def test_r1_lista_vazia_levanta_value_error():
    with pytest.raises(ValueError):
        search([])


# Entradas inválidas: zero e negativos causam IndexError (frq[i] com i<0 ou
# índice fora do intervalo ao incrementar). Fixa o comportamento atual.
def test_r1_zero_na_lista_levanta_index_error_nao_ocorre():
    # max([0]) == 0 -> frq = [0]; frq[0] += 1 é válido; laço de 1 até len(frq)
    # não executa; retorno -1.
    assert search([0]) == -1


def test_r1_zero_com_outros_valores_validos():
    # 0 não é contado como candidato (laço começa em 1)
    assert search([0, 0, 1]) == 1


def test_r1_negativo_na_lista_levanta_index_error():
    with pytest.raises(IndexError):
        search([-1, 2, 2])


def test_r1_negativo_com_maximo_positivo_levanta_index_error():
    with pytest.raises(IndexError):
        search([3, -2])
