import pytest

from alvo import correct_bracketing


# R1: brackets é uma string de "<" e ">".
# Retorna True se cada bracket de abertura tem um bracket de fechamento correspondente.


def test_r1_unico_abertura_retorna_false():
    # Exemplo da docstring
    assert correct_bracketing("<") is False


def test_r1_par_simples_retorna_true():
    # Exemplo da docstring
    assert correct_bracketing("<>") is True


def test_r1_pares_aninhados_retornam_true():
    # Exemplo da docstring
    assert correct_bracketing("<<><>>") is True


def test_r1_fechamento_antes_de_abertura_retorna_false():
    # Exemplo da docstring
    assert correct_bracketing("><<>") is False


def test_r1_apenas_fechamento_retorna_false():
    # Fechamento sem abertura correspondente
    assert correct_bracketing(">") is False


def test_r1_multiplas_aberturas_sem_fechamento_retornam_false():
    # Aberturas sem fechamento correspondente
    assert correct_bracketing("<<<") is False


def test_r1_multiplos_fechamentos_sem_abertura_retornam_false():
    # Fechamentos sem abertura correspondente
    assert correct_bracketing(">>>") is False


def test_r1_pares_sequenciais_retornam_true():
    # Pares consecutivos, cada abertura com seu fechamento
    assert correct_bracketing("<><><>") is True


def test_r1_aninhamento_profundo_retorna_true():
    # Aninhamento profundo e balanceado
    assert correct_bracketing("<<<>>>") is True


def test_r1_aninhamento_profundo_sem_fechar_todos_retorna_false():
    # Uma abertura a mais que fechamentos
    assert correct_bracketing("<<<>>") is False


def test_r1_fechamento_extra_no_fim_retorna_false():
    # Balanceado, mas com um fechamento sobrando no fim
    assert correct_bracketing("<>>") is False


def test_r1_fechamento_fora_de_ordem_no_meio_retorna_false():
    # Contagem total igual, mas um fechamento aparece antes da abertura
    assert correct_bracketing("<><>>") is False


def test_r1_string_vazia_retorna_true():
    # Caso-limite: nenhum bracket, nada pendente de fechamento
    assert correct_bracketing("") is True
