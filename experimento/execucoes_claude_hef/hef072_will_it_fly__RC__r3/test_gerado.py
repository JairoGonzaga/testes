import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 — Retorna True somente se a lista for palindrômica E sum(q) <= w
# ---------------------------------------------------------------------------

# --- Exemplos da docstring ---------------------------------------------------

def test_r1_exemplo_docstring_desbalanceada_soma_ok_retorna_false():
    # 1+2 <= 5, mas [1, 2] não é palíndromo
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_docstring_palindromo_soma_acima_do_limite_retorna_false():
    # [3, 2, 3] é palíndromo, mas soma 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_docstring_palindromo_soma_dentro_do_limite_retorna_true():
    # [3, 2, 3] é palíndromo e soma 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_docstring_elemento_unico_retorna_true():
    # [3] é palíndromo e soma 3 <= 5
    assert will_it_fly([3], 5) is True


# --- Caminho: sum(q) > w (ramo de retorno antecipado False) ------------------

def test_r1_soma_maior_que_w_palindromo_retorna_false():
    assert will_it_fly([1, 2, 1], 3) is False  # soma 4 > 3


def test_r1_soma_maior_que_w_nao_palindromo_retorna_false():
    assert will_it_fly([1, 2], 2) is False  # soma 3 > 2


def test_r1_soma_maior_que_w_por_um_retorna_false():
    assert will_it_fly([5], 4) is False  # soma 5 > 4


# --- Limite: sum(q) == w (fronteira da comparação >) -------------------------

def test_r1_soma_igual_a_w_palindromo_retorna_true():
    assert will_it_fly([1, 2, 1], 4) is True  # soma 4 == 4


def test_r1_soma_igual_a_w_elemento_unico_retorna_true():
    assert will_it_fly([7], 7) is True


def test_r1_soma_igual_a_w_nao_palindromo_retorna_false():
    assert will_it_fly([1, 2], 3) is False  # soma 3 == 3, mas não é palíndromo


# --- Limite: sum(q) == w - 1 (logo abaixo da fronteira) ----------------------

def test_r1_soma_um_abaixo_de_w_palindromo_retorna_true():
    assert will_it_fly([1, 2, 1], 5) is True  # soma 4 < 5


def test_r1_soma_um_abaixo_de_w_nao_palindromo_retorna_false():
    assert will_it_fly([1, 2], 4) is False  # soma 3 < 4, mas desbalanceada


# --- Caminho: laço de verificação de palíndromo ------------------------------

def test_r1_palindromo_par_de_elementos_iguais_retorna_true():
    assert will_it_fly([4, 4], 10) is True


def test_r1_nao_palindromo_par_de_elementos_diferentes_retorna_false():
    assert will_it_fly([4, 5], 10) is False


def test_r1_palindromo_comprimento_impar_retorna_true():
    assert will_it_fly([1, 2, 3, 2, 1], 20) is True


def test_r1_nao_palindromo_diferenca_no_meio_retorna_false():
    # Extremos iguais, mas o par interno difere
    assert will_it_fly([1, 2, 3, 4, 1], 20) is False


def test_r1_nao_palindromo_diferenca_no_primeiro_par_retorna_false():
    assert will_it_fly([1, 2, 3, 2, 3], 20) is False


def test_r1_nao_palindromo_diferenca_no_ultimo_par_retorna_false():
    assert will_it_fly([3, 2, 3, 2, 1], 20) is False


def test_r1_palindromo_com_zeros_retorna_true():
    assert will_it_fly([0, 0, 0], 0) is True


# --- Caminho: lista vazia ----------------------------------------------------

def test_r1_lista_vazia_com_w_zero_retorna_true():
    # sum([]) == 0 <= 0; laço não executa; retorna True
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_w_positivo_retorna_true():
    assert will_it_fly([], 10) is True


def test_r1_lista_vazia_com_w_negativo_retorna_false():
    # sum([]) == 0 > -1
    assert will_it_fly([], -1) is False


# --- Valores negativos e w negativo ------------------------------------------

def test_r1_soma_negativa_palindromo_retorna_true():
    assert will_it_fly([-1, -2, -1], 0) is True  # soma -4 <= 0


def test_r1_w_negativo_com_soma_maior_retorna_false():
    assert will_it_fly([-1, -1], -3) is False  # soma -2 > -3


def test_r1_w_negativo_soma_igual_palindromo_retorna_true():
    assert will_it_fly([-2, -2], -4) is True  # soma -4 == -4


def test_r1_nao_palindromo_com_negativos_retorna_false():
    assert will_it_fly([-1, -2], 0) is False  # soma -3 <= 0, desbalanceada


# --- Entradas de tipos diferentes de lista (comportamento atual) -------------

def test_r1_tupla_palindromo_retorna_true():
    # sum e indexação funcionam com tupla; o código não exige list
    assert will_it_fly((1, 2, 1), 4) is True


def test_r1_string_palindromo_soma_gera_erro_de_tipo():
    # sum() sobre str levanta TypeError; comportamento atual
    with pytest.raises(TypeError):
        will_it_fly("aba", 10)


def test_r1_elementos_nao_numericos_em_lista_gera_erro_de_tipo():
    # sum() com strings levanta TypeError antes da comparação de palíndromo
    with pytest.raises(TypeError):
        will_it_fly(["a", "b", "a"], 10)


def test_r1_w_nao_numerico_gera_erro_de_tipo():
    # comparação int > str levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly([1, 2, 1], "10")


def test_r1_entrada_none_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        will_it_fly(None, 10)


def test_r1_w_none_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        will_it_fly([1], None)


def test_r1_q_inteiro_gera_erro_de_tipo():
    # sum(int) não é suportado
    with pytest.raises(TypeError):
        will_it_fly(5, 10)


# --- Floats -------------------------------------------------------------------

def test_r1_floats_palindromo_dentro_do_limite_retorna_true():
    assert will_it_fly([1.5, 2.0, 1.5], 5.0) is True  # soma 5.0 == 5.0


def test_r1_floats_palindromo_acima_do_limite_retorna_false():
    assert will_it_fly([1.5, 2.0, 1.5], 4.9) is False  # soma 5.0 > 4.9


def test_r1_floats_nao_palindromo_retorna_false():
    assert will_it_fly([1.0, 2.0], 10.0) is False


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import will_it_fly


class _RegistraAcessos(list):
    """Lista que registra os índices acessados via __getitem__."""

    def __init__(self, *args):
        super().__init__(*args)
        self.acessos = []

    def __getitem__(self, idx):
        self.acessos.append(idx)
        return super().__getitem__(idx)


class _NaoReflexivo:
    """Objeto cuja igualdade não é reflexiva: x != x é True."""

    def __ne__(self, outro):
        return True

    def __eq__(self, outro):
        return False

    def __hash__(self):
        return id(self)


def test_r1_laco_nao_acessa_indice_central_em_palindromo_impar():
    # Com 'i < j', o laço para antes de comparar o elemento central consigo mesmo.
    # Com 'i <= j', o índice central (2) seria acessado.
    q = _RegistraAcessos([1, 2, 3, 2, 1])
    assert will_it_fly(q, 100) is True
    assert 2 not in q.acessos


def test_r1_laco_acessa_somente_pares_externos_palindromo_impar():
    q = _RegistraAcessos([1, 2, 3, 2, 1])
    will_it_fly(q, 100)
    assert sorted(set(q.acessos)) == [0, 1, 3, 4]


def test_r1_laco_nao_acessa_indice_central_em_palindromo_de_tres():
    q = _RegistraAcessos([5, 9, 5])
    assert will_it_fly(q, 100) is True
    assert 1 not in q.acessos


def test_r1_laco_nao_executa_para_elemento_unico():
    # Com 'i <= j' e len==1, i=0 e j=0 entrariam no laço e leriam q[0].
    q = _RegistraAcessos([7])
    assert will_it_fly(q, 100) is True
    assert q.acessos == []


def test_r1_laco_nao_executa_para_lista_vazia_sem_acesso():
    # Com 'i <= j' e len==0, j == -1 e i == 0: 0 <= -1 é falso, mas
    # confirma que nenhum acesso ocorre.
    q = _RegistraAcessos([])
    assert will_it_fly(q, 100) is True
    assert q.acessos == []




