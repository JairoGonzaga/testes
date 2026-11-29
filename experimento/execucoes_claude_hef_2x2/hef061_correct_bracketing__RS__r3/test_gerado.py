import pytest

from alvo import correct_bracketing


# R1 — exemplos da docstring


def test_r1_unico_parentese_aberto_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_par_simples_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_pares_aninhados_retornam_true():
    assert correct_bracketing("(()())") is True


def test_r1_fechamento_antes_de_abertura_retorna_false():
    assert correct_bracketing(")(()") is False


# R1 — caminho: string vazia (laço não executa, depth == 0)


def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# R1 — caminho: depth < 0 (ramo do if de retorno antecipado)


def test_r1_fechamento_sem_abertura_retorna_false():
    assert correct_bracketing(")") is False


def test_r1_fechamento_extra_apos_par_retorna_false():
    assert correct_bracketing("())") is False


def test_r1_depth_negativo_no_meio_retorna_false_mesmo_com_saldo_final_zero():
    # saldo final é 0, mas depth fica negativo no meio
    assert correct_bracketing(")()(") is False


# R1 — caminho: depth == 0 ao final (retorno True)


def test_r1_sequencia_de_pares_separados_retorna_true():
    assert correct_bracketing("()()()") is True


def test_r1_aninhamento_profundo_retorna_true():
    assert correct_bracketing("((((()))))") is True


# R1 — caminho: depth > 0 ao final (retorno False)


def test_r1_varios_abertos_sem_fechar_retorna_false():
    assert correct_bracketing("(((") is False


def test_r1_par_faltando_fechamento_no_fim_retorna_false():
    assert correct_bracketing("(()") is False


# R1 — valores-limite de depth: 0 -> 1 -> 0 e 1 -> 0 -> -1


def test_r1_limite_depth_sobe_de_zero_para_um_e_volta_a_zero():
    assert correct_bracketing("()") is True


def test_r1_limite_depth_desce_de_um_para_zero_e_depois_para_menos_um():
    assert correct_bracketing("())") is False


def test_r1_limite_depth_exatamente_zero_nao_dispara_retorno_antecipado():
    # depth chega a 0 no meio, mas não é < 0; deve continuar e retornar True
    assert correct_bracketing("()()") is True


def test_r1_limite_depth_nao_negativo_quando_fecha_no_ultimo_caractere():
    assert correct_bracketing("(()") is False


# R1 — entradas que não são "(" nem ")": caem no else e contam como fechamento


def test_r1_caractere_nao_parentese_conta_como_fechamento_retorna_false():
    assert correct_bracketing("a") is False


def test_r1_caractere_nao_parentese_apos_abertura_fecha_o_par():
    assert correct_bracketing("(a") is True


def test_r1_espacos_contam_como_fechamento():
    assert correct_bracketing("( )") is True
    assert correct_bracketing(" ") is False


def test_r1_colchetes_contam_como_fechamento():
    assert correct_bracketing("[") is False
    assert correct_bracketing("([)") is True


# R1 — tipo de retorno (booleano estrito)


@pytest.mark.parametrize(
    "entrada",
    ["", "()", "(", ")", "(()", "())", "a", "(()())"],
)
def test_r1_retorno_e_sempre_bool(entrada):
    resultado = correct_bracketing(entrada)
    assert isinstance(resultado, bool)


# R1 — entradas inválidas (tipo não-string)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(10)


def test_r1_lista_de_caracteres_e_aceita_e_funciona():
    # iteração sobre lista de strings: "(" e ")" são itens válidos
    assert correct_bracketing(["(", ")"]) is True
    assert correct_bracketing([")", "("]) is False


# R1 — sequências longas (estresse do laço)


def test_r1_sequencia_longa_balanceada_retorna_true():
    assert correct_bracketing("()" * 10000) is True


def test_r1_sequencia_longa_aninhada_balanceada_retorna_true():
    entrada = "(" * 5000 + ")" * 5000
    assert correct_bracketing(entrada) is True


def test_r1_sequencia_longa_desbalanceada_no_fim_retorna_false():
    entrada = "(" * 5000 + ")" * 4999
    assert correct_bracketing(entrada) is False
