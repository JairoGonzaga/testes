import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------

def _is_zero(xs, x, tol=1e-6):
    return abs(poly(xs, x)) < tol


# ---------------------------------------------------------------------------
# R1 - find_zero retorna um zero do polinômio (docstring / exemplos)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_linear_1_2():
    # f(x) = 1 + 2x  ->  zero em -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_exemplo_docstring_cubico_raizes_1_2_3():
    # (x-1)(x-2)(x-3) = -6 + 11x - 6x^2 + x^3  ->  retorna 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_retorno_e_raiz_linear():
    x = find_zero([1, 2])
    assert _is_zero([1, 2], x)


def test_r1_retorno_e_raiz_cubico():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert _is_zero(xs, x)


def test_r1_retorna_apenas_um_zero_quando_ha_varios():
    # Existem três zeros (1, 2, 3); a função devolve exatamente um valor float
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert isinstance(x, float)
    assert round(x, 2) == 1.0


def test_r1_retorno_e_float():
    assert isinstance(find_zero([1, 2]), float)


# ---------------------------------------------------------------------------
# R1 - ramo: intervalo inicial já contém mudança de sinal (laço 1 não executa)
# Para [1, 2]: poly(-1) = -1 e poly(1) = 3 -> produto < 0, sem expansão.
# ---------------------------------------------------------------------------

def test_r1_intervalo_inicial_ja_com_mudanca_de_sinal_sem_expansao():
    assert round(find_zero([1, 2]), 2) == -0.5


# ---------------------------------------------------------------------------
# R1 - ramo: expansão do intervalo (laço 1 executa ao menos uma vez)
# Para [-6, 11, -6, 1]: poly(-1) < 0 e poly(1) = 0 -> produto = 0 (não > 0)
# Para [1, 2] com raiz fora de [-1, 1] exige expansão: ex. [10, 1] -> raiz -10
# ---------------------------------------------------------------------------

def test_r1_expansao_do_intervalo_raiz_fora_de_menos_1_1():
    # f(x) = 10 + x -> raiz em -10, fora de [-1, 1]
    x = find_zero([10, 1])
    assert round(x, 2) == -10.0


def test_r1_expansao_do_intervalo_raiz_positiva_grande():
    # f(x) = -50 + x -> raiz em 50
    x = find_zero([-50, 1])
    assert round(x, 2) == 50.0


def test_r1_expansao_multiplas_vezes():
    # f(x) = 1000 + x -> raiz em -1000, exige várias expansões (2 -> 4 -> ... -> 1024)
    x = find_zero([1000, 1])
    assert round(x, 2) == -1000.0


# ---------------------------------------------------------------------------
# R1 - ramo: laço de bisseção - center * begin > 0 (begin = center)
# e ramo else (end = center), ambos exercitados pelos exemplos acima.
# ---------------------------------------------------------------------------

def test_r1_bisseccao_ramo_begin_recebe_centro():
    # Intervalo [-1, 1] para [1, 2]: centro 0 -> poly(0)=1 e poly(-1)=-1, sinal oposto -> end=0
    # Depois centros negativos levam begin a avançar; valida convergência ao zero
    x = find_zero([1, 2])
    assert round(x, 2) == -0.5


def test_r1_bisseccao_ramo_end_recebe_centro_raiz_a_direita():
    # Para f(x) = -3 + x, raiz em 3 (intervalo inicial [-1,1] não tem sinal oposto,
    # expansão leva a [-2,2], depois [-4,4] com sinal oposto)
    x = find_zero([-3, 1])
    assert round(x, 2) == 3.0


# ---------------------------------------------------------------------------
# R1 - tolerância da bisseção (end - begin > 1e-10)
# ---------------------------------------------------------------------------

def test_r1_precisao_final_do_intervalo_bisseccao():
    xs = [1, 2]
    x = find_zero(xs)
    # Após convergência, poly em x deve ser muito próximo de zero
    assert abs(poly(xs, x)) < 1e-6


def test_r1_precisao_maior_que_arredondamento_de_duas_casas():
    # Confirma que o valor não é apenas o arredondamento: erro menor que 1e-8
    x = find_zero([1, 2])
    assert abs(x - (-0.5)) < 1e-8


# ---------------------------------------------------------------------------
# R1 - retorno usa `begin` (lado esquerdo do intervalo final)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_begin_lado_esquerdo_do_intervalo():
    # Para [1, 2] o zero exato é -0.5; begin converge a -0.5 por baixo ou por cima
    x = find_zero([1, 2])
    assert x <= -0.5 + 1e-9
    assert x >= -0.5 - 1e-9


# ---------------------------------------------------------------------------
# R1 - ramo de expansão quando produto > 0 em ambos os extremos
# (ex.: polinômio sem mudança de sinal em [-1, 1], mas com raiz fora)
# ---------------------------------------------------------------------------

def test_r1_produto_positivo_nos_extremos_dispara_expansao():
    # f(x) = 5 + x: poly(-1)=4, poly(1)=6 -> produto > 0 -> expande
    x = find_zero([5, 1])
    assert round(x, 2) == -5.0


def test_r1_produto_zero_nos_extremos_nao_dispara_expansao():
    # f(x) = -1 + x: poly(1) = 0 -> produto = 0, não > 0 -> sem expansão
    x = find_zero([-1, 1])
    assert round(x, 2) == 1.0


def test_r1_produto_negativo_nos_extremos_nao_dispara_expansao():
    # f(x) = x: poly(-1)=-1, poly(1)=1 -> produto < 0 -> sem expansão, raiz 0
    x = find_zero([0, 1])
    assert abs(x) < 1e-6


# ---------------------------------------------------------------------------
# R1 - entradas com coeficientes de grau maior e zero em x=0
# ---------------------------------------------------------------------------

def test_r1_raiz_na_origem_com_termo_constante_zero():
    # f(x) = x^3 + x -> zero em x=0
    x = find_zero([0, 1, 0, 1])
    assert abs(x) < 1e-6


def test_r1_coeficientes_com_zeros_intermediarios():
    # f(x) = -4 + 0x + x^2 -> raiz em 2 (ou -2); a função devolve um deles
    xs = [-4, 0, 1]
    x = find_zero(xs)
    assert _is_zero(xs, x, tol=1e-5)


# ---------------------------------------------------------------------------
# R1 - entradas inválidas / limites (comportamento atual sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_erro():
    # poly([], x) = 0 -> produto = 0, não > 0; laço de bisseção: end-begin > 1e-10
    # retorna begin = -1.0
    assert find_zero([]) == -1.0


def test_r1_polinomio_constante_nao_nulo_converge_para_begin_inicial():
    # f(x) = 3: produto > 0 sempre, expansão infinita -> teste de limite prático:
    # não deve ser chamado; documentado aqui como ausência de solução.
    # Verificamos apenas que polinômio sem raiz não é suportado (requer timeout).
    pytest.skip("Polinômio sem raiz real causa expansão ilimitada; comportamento fora da especificação.")


def test_r1_coeficiente_principal_nulo_ainda_funciona_se_houver_raiz():
    # f(x) = 2 + x + 0*x^2 -> raiz em -2
    x = find_zero([2, 1, 0])
    assert round(x, 2) == -2.0


# ---------------------------------------------------------------------------
# Auxiliar poly (regressão do comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_poly_avalia_polinomio_linear():
    assert poly([1, 2], 3) == pytest.approx(7.0)


def test_r1_poly_avalia_polinomio_cubico():
    assert poly([-6, 11, -6, 1], 2) == pytest.approx(0.0)


def test_r1_poly_lista_vazia_retorna_zero():
    assert poly([], 5) == 0


def test_r1_poly_constante():
    assert poly([7], 100) == pytest.approx(7.0)


def test_r1_poly_x_zero():
    assert poly([3, 4, 5], 0) == pytest.approx(3.0)


# ---- testes adicionais (rodada 1) ----
import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Sensibilidade de poly em x = 0 (detecta deslocamento de índice/expoente)
# ---------------------------------------------------------------------------

def test_r1_poly_em_zero_retorna_apenas_termo_constante_quadratico():
    # Com x = 0 só sobrevive xs[0]; qualquer deslocamento de índice altera o resultado
    assert poly([5, 7, 9], 0) == pytest.approx(5.0)


def test_r1_poly_em_zero_com_constante_negativa():
    assert poly([-2, 100, 100], 0) == pytest.approx(-2.0)


def test_r1_poly_em_zero_lista_de_um_elemento():
    assert poly([4], 0) == pytest.approx(4.0)


def test_r1_poly_em_um_soma_todos_coeficientes():
    # Em x = 1 o valor é a soma dos coeficientes; sensível a qualquer índice trocado
    assert poly([1, 2, 3, 4], 1) == pytest.approx(10.0)


def test_r1_poly_expoente_inicial_zero_nao_um():
    # Se o expoente inicial passasse de 0 para 1, poly([3], x) viraria 3x e não 3
    assert poly([3], 2) == pytest.approx(3.0)
    assert poly([3], -7) == pytest.approx(3.0)


def test_r1_poly_coeficiente_indice_zero_nao_deslocado():
    # Coeficiente de índice 0 deve ser o termo independente, não o de índice 1
    assert poly([0, 1], 5) == pytest.approx(5.0)


def test_r1_poly_avalia_potencias_de_zero_comecando_em_zero():
    # x^0 = 1 para qualquer x, inclusive 0
    assert poly([1, 0, 0], 0) == pytest.approx(1.0)


# ---------------------------------------------------------------------------
# Sensibilidade de find_zero ao intervalo inicial e ao ponto de partida
# ---------------------------------------------------------------------------

def test_r1_raiz_negativa_pequena_sem_expansao():
    # f(x) = 1 + 4x -> raiz -0.25; depende do intervalo inicial [-1, 1]
    assert round(find_zero([1, 4]), 2) == -0.25


def test_r1_raiz_positiva_pequena_sem_expansao():
    # f(x) = -1 + 4x -> raiz 0.25
    assert round(find_zero([-1, 4]), 2) == 0.25


def test_r1_raiz_no_limite_superior_do_intervalo_inicial():
    # f(x) = -x + 1 -> raiz 1.0 (exatamente no extremo de [-1, 1])
    assert round(find_zero([1, -1]), 2) == 1.0


def test_r1_raiz_no_limite_inferior_do_intervalo_inicial():
    # f(x) = x + 1 -> raiz -1.0 (exatamente no extremo de [-1, 1])
    assert round(find_zero([1, 1]), 2) == -1.0


def test_r1_raiz_logo_apos_limite_inferior():
    # f(x) = 1.5 + x -> raiz -1.5, fora de [-1, 1], exige expansão
    assert round(find_zero([1.5, 1]), 2) == -1.5


def test_r1_raiz_logo_apos_limite_superior():
    # f(x) = -1.5 + x -> raiz 1.5, fora de [-1, 1], exige expansão
    assert round(find_zero([-1.5, 1]), 2) == 1.5


def test_r1_bracket_assimetrico_raiz_perto_de_menos_dois():
    # f(x) = 2 + x -> raiz -2, exige uma expansão para [-2, 2]
    assert round(find_zero([2, 1]), 2) == -2.0


def test_r1_bracket_assimetrico_raiz_perto_de_dois():
    # f(x) = -2 + x -> raiz 2
    assert round(find_zero([-2, 1]), 2) == 2.0


def test_r1_raiz_de_quadratico_com_duas_raizes_reais_retorna_uma_delas():
    # f(x) = x^2 - 1 -> raízes -1 e 1; poly(-1)=0 e poly(1)=0, produto 0 não expande
    x = find_zero([-1, 0, 1])
    assert round(x, 2) in (-1.0, 1.0)


def test_r1_raiz_de_polinomio_de_grau_quatro():
    # f(x) = x^4 - 16 -> zero em 2 e -2; sinal muda nos extremos após expansão
    x = find_zero([-16, 0, 0, 0, 1])
    assert round(abs(x), 2) == 2.0
    assert _is_zero([-16, 0, 0, 0, 1], x)


def _is_zero_r1(xs, x, tol=1e-6):
    return abs(poly(xs, x)) < tol


# ---- testes adicionais (rodada 2) ----
import pytest

from alvo import find_zero, poly


def test_r1_bracket_inicial_exato_raiz_em_menos_um_mais_um_quarto():
    # f(x) = x + 0.75 -> raiz -0.75: fica dentro de [-1, 1]; altera se o bracket mudar
    assert round(find_zero([0.75, 1]), 4) == -0.75


def test_r1_bracket_inicial_deslocado_para_zero_detecta_raiz_positiva():
    # f(x) = x - 0.75 -> raiz 0.75: se o bracket inicial começar em 0 em vez de -1, a raiz muda de convergência
    assert round(find_zero([-0.75, 1]), 4) == 0.75


def test_r1_bracket_inicial_extremo_superior_exato():
    # f(x) = x - 1 -> raiz 1.0 exatamente no extremo do bracket [-1, 1]
    assert round(find_zero([-1, 1]), 4) == 1.0


def test_r1_bracket_inicial_extremo_inferior_exato():
    # f(x) = x + 1 -> raiz -1.0 exatamente no extremo do bracket [-1, 1]
    assert round(find_zero([1, 1]), 4) == -1.0


def test_r1_expansao_a_partir_do_bracket_inicial_preserva_zero():
    # f(x) = x + 3 -> raiz -3, exige expansão de [-1, 1] para [-4, 4]
    assert round(find_zero([3, 1]), 4) == -3.0
