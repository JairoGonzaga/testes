import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring: retorna True se todo "<" tem um ">" correspondente.

def test_r1_unico_abre_sem_fechamento_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_pares_aninhados_e_sequenciais_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_fechamento_antes_da_abertura_retorna_false():
    assert correct_bracketing("><<>") is False


# R1 — Valores-limite (fronteiras) derivados da regra de correspondência.

def test_r1_string_vazia_retorna_true():
    # Sem nenhum "<" pendente, todo "<" (inexistente) tem correspondente.
    assert correct_bracketing("") is True


def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(">") is False


def test_r1_multiplos_aberturas_sem_fechamento_retorna_false():
    assert correct_bracketing("<<<") is False


def test_r1_aberturas_com_fechamento_insuficiente_retorna_false():
    assert correct_bracketing("<<>") is False


def test_r1_fechamentos_em_excesso_retorna_false():
    assert correct_bracketing("<>>") is False


def test_r1_par_isolado_apos_fechamento_invalido_retorna_false():
    # Mesmo que haja um par válido depois, o ">" inicial não tem abertura.
    assert correct_bracketing("><>") is False


def test_r1_varios_pares_sequenciais_retorna_true():
    assert correct_bracketing("<><><>") is True


def test_r1_aninhamento_profundo_retorna_true():
    assert correct_bracketing("<<<>>>") is True


# R1 — Entradas inválidas: a especificação define o alfabeto como apenas "<" e ">".
# Não há regra sobre o tratamento de outros caracteres, portanto não são testados.
</br>
