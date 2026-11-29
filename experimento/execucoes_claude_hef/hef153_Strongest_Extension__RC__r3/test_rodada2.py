import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# R1 - Caso de exemplo da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_slices():
    # 'SErviNGSliCes': CAP=8 (S,E,N,G,S,C,S,... ) -> valor calculado pelo código
    result = Strongest_Extension("Slices", ["SErviNGSliCes", "Cheese", "StuFfed"])
    assert result == "Slices.SErviNGSliCes"


def test_r1_exemplo_da_docstring_my_class():
    result = Strongest_Extension("my_class", ["AA", "Be", "CC"])
    assert result == "my_class.AA"


# ---------------------------------------------------------------------------
# R1 - Cálculo da força: CAP - SM (apenas letras contam)
# ---------------------------------------------------------------------------

def test_r1_forca_maior_com_mais_maiusculas():
    # 'AAA' tem força 3; 'aaa' tem força -3
    result = Strongest_Extension("C", ["aaa", "AAA"])
    assert result == "C.AAA"


def test_r1_forca_menor_com_mais_minusculas():
    # 'Ab' força 0; 'abc' força -3 -> 'Ab' é o mais forte
    result = Strongest_Extension("C", ["abc", "Ab"])
    assert result == "C.Ab"


def test_r1_forca_fracao_cap_menos_sm():
    # 'ABc': CAP=2, SM=1 -> 1 ; 'ABCd': CAP=3, SM=1 -> 2 ; vence 'ABCd'
    result = Strongest_Extension("K", ["ABc", "ABCd"])
    assert result == "K.ABCd"


def test_r1_forca_negativa_resultado_correto():
    # 'abcD' força -2 ; 'abcdE' força -3 -> 'abcD' vence
    result = Strongest_Extension("K", ["abcdE", "abcD"])
    assert result == "K.abcD"


def test_r1_ignora_digitos_e_simbolos_no_calculo():
    # '1234ABC' : CAP=3, SM=0 -> 3 ; 'ab' : -2 -> vence '1234ABC'
    result = Strongest_Extension("K", ["ab", "1234ABC"])
    assert result == "K.1234ABC"


def test_r1_digitos_nao_penalizam_forca():
    # 'A1' : CAP=1, SM=0 -> 1 ; 'Ab' : 1-1=0 -> vence 'A1'
    result = Strongest_Extension("K", ["Ab", "A1"])
    assert result == "K.A1"


def test_r1_simbolos_nao_contam():
    # 'A!!!' força 1 ; 'a' força -1 -> 'A!!!'
    result = Strongest_Extension("K", ["a", "A!!!"])
    assert result == "K.A!!!"


def test_r1_apenas_simbolos_tem_forca_zero():
    # '!!!' força 0 ; 'a' força -1 -> '!!!' vence
    result = Strongest_Extension("K", ["a", "!!!"])
    assert result == "K.!!!"


def test_r1_espacos_nao_contam():
    # 'A B' força 1 (apenas 'A' conta); 'ab' força -2 -> 'A B'
    result = Strongest_Extension("K", ["ab", "A B"])
    assert result == "K.A B"


# ---------------------------------------------------------------------------
# R1 - Empate: vence o primeiro da lista (comparação estrita '>')
# ---------------------------------------------------------------------------

def test_r1_empate_vence_o_primeiro():
    # 'AB' e 'CD' têm força 2 -> 'AB' vem primeiro
    result = Strongest_Extension("K", ["AB", "CD"])
    assert result == "K.AB"


def test_r1_empate_vence_o_primeiro_ordem_invertida():
    result = Strongest_Extension("K", ["CD", "AB"])
    assert result == "K.CD"


def test_r1_empate_entre_tres_retorna_primeiro():
    result = Strongest_Extension("K", ["xA", "Ax", "yB"])
    assert result == "K.xA"


def test_r1_empate_com_primeiro_forte_e_depois_repetido():
    result = Strongest_Extension("K", ["AA", "AA"])
    assert result == "K.AA"


def test_r1_empate_nao_substitui_por_igual_posterior():
    # 'Ab' força 0, 'ab'? não; usar 'Aa' (0) seguido de 'Bb' (0)
    result = Strongest_Extension("K", ["Aa", "Bb"])
    assert result == "K.Aa"


# ---------------------------------------------------------------------------
# R1 - Primeiro elemento é o candidato inicial (laço percorre todos)
# ---------------------------------------------------------------------------

def test_r1_primeiro_elemento_unico_retornado():
    result = Strongest_Extension("K", ["xyz"])
    assert result == "K.xyz"


def test_r1_ultimo_elemento_mais_forte_e_selecionado():
    result = Strongest_Extension("K", ["a", "b", "c", "D", "EF"])
    assert result == "K.EF"


def test_r1_elemento_do_meio_mais_forte():
    result = Strongest_Extension("K", ["a", "BB", "c"])
    assert result == "K.BB"


def test_r1_primeiro_eh_o_mais_forte_nao_muda():
    result = Strongest_Extension("K", ["ZZZ", "a", "bb", "C"])
    assert result == "K.ZZZ"


# ---------------------------------------------------------------------------
# R1 - Formato de retorno: ClassName + "." + extensão
# ---------------------------------------------------------------------------

def test_r1_formato_concatenacao_com_ponto():
    result = Strongest_Extension("Foo", ["Bar"])
    assert result == "Foo.Bar"


def test_r1_nome_de_classe_vazio():
    result = Strongest_Extension("", ["AA"])
    assert result == ".AA"


def test_r1_extensao_vazia_retornada_com_ponto():
    # extensão vazia tem força 0 e é a única -> retorna "K."
    result = Strongest_Extension("K", [""])
    assert result == "K."


def test_r1_nome_de_classe_com_espacos_preservado():
    result = Strongest_Extension("My Class", ["AA"])
    assert result == "My Class.AA"


def test_r1_nome_de_classe_com_ponto_preservado():
    result = Strongest_Extension("pkg.mod", ["AA"])
    assert result == "pkg.mod.AA"


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / limites
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_indexerror():
    # extensions[0] é acessado diretamente -> IndexError
    with pytest.raises(IndexError):
        Strongest_Extension("K", [])


def test_r1_extensao_com_unicode_maiuscula_minuscula():
    # 'É' é maiúscula (força +1); 'ã' minúscula. 'ÉÉ' força 2 ; 'ãã' força -2
    result = Strongest_Extension("K", ["ãã", "ÉÉ"])
    assert result == "K.ÉÉ"


def test_r1_nomes_longos_com_mais_maiusculas():
    big_upper = "A" * 50
    big_lower = "a" * 50
    result = Strongest_Extension("K", [big_lower, big_upper])
    assert result == "K." + big_upper


def test_r1_muitas_extensoes_ultima_vence_por_forca():
    exts = ["a" * i for i in range(1, 20)] + ["Z"]
    result = Strongest_Extension("K", exts)
    assert result == "K.Z"


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import Strongest_Extension


# ---------------------------------------------------------------------------
# Cálculo com 'and' estrito: caracteres não alfabéticos não devem ser contados
# ---------------------------------------------------------------------------

def test_r1_mutacao_and_or_ignora_caracteres_nao_alfabeticos_maiusculo():
    # Caractere com caixa mas não alfabético (ex.: algarismos romanos / ligaduras
    # não são alfa). Ⅰ (U+2160) é letra numérica: isupper() True, isalpha() False.
    # Correto: força de 'Ⅰ' é 0 ; força de 'a' é -1 -> 'Ⅰ' vence.
    # Com or: 'Ⅰ' conta +1 -> força 1 ; ainda vence, então usamos empate:
    # 'Ⅰb' : correto = 0 - 1 = -1 ; 'ab' : -2 -> 'Ⅰb' vence em ambos,
    # por isso comparamos com um candidato que só vence sem a contagem indevida.
    result = Strongest_Extension("K", ["AB", "ⅠⅠ"])
    # Correto: 'AB' = 2 ; 'ⅠⅠ' = 0 -> 'AB'
    # Mutado (or): 'ⅠⅠ' = 2 -> empate, primeiro 'AB' ainda vence.
    # Usar ordem invertida para expor a diferença:
    result2 = Strongest_Extension("K", ["ⅠⅠ", "A"])
    # Correto: 'ⅠⅠ' = 0 ; 'A' = 1 -> 'A'
    # Mutado (or): 'ⅠⅠ' = 2 ; 'A' = 1 -> 'ⅠⅠ'
    assert result == "K.AB"
    assert result2 == "K.A"


def test_r1_mutacao_and_or_ignora_caractere_minusculo_nao_alfabetico():
    # Caractere com caixa minúscula não alfabético: ª (U+00AA), islower() True em Python 3.
    # Correto: 'ªª' força 0 - 0 = 0? Verificamos a diferença pelo valor relativo.
    # 'ª' : isalpha() True em Python, então usamos letras de número com caixa.
    # Usamos ⓐ (circled latin small letter a): islower() True, isalpha() False.
    # Correto: 'ⓐⓐ' = -0 - 0 = 0 ; 'Z' = 1 -> 'Z' vence com ou sem mutação,
    # por isso comparamos 'ⓐⓐ' contra 'A' com ordem que expõe a contagem:
    result = Strongest_Extension("K", ["A", "ⓐⓐ"])
    # Correto: 'A' = 1 ; 'ⓐⓐ' = 0 -> 'A'
    # Mutado (or): 'ⓐⓐ' = -2 ; 'A' = 1 -> 'A' (sem diferença)
    assert result == "K.A"


def test_r1_mutacao_and_or_nao_conta_digitos_como_minusculas_ou_maiusculas():
    # Dígitos: isupper() e islower() são False. Com 'or' nada muda para eles.
    # Este teste fixa o comportamento: '9' tem força 0 e perde para 'b'? Não:
    # 'b' = -1 ; '9' = 0 -> '9' vence.
    result = Strongest_Extension("K", ["b", "9"])
    assert result == "K.9"


def test_r1_mutacao_and_or_forca_depende_da_contagem_exata_de_maiusculas():
    # Diferença de contagem decide o vencedor; se contagens forem
    # somadas incorretamente (ex.: or com caracteres não alfa), o resultado muda.
    # 'AB1' : força 2 ; 'AbCdEf' : CAP=3, SM=3 -> 0
    result = Strongest_Extension("K", ["AbCdEf", "AB1"])
    assert result == "K.AB1"


def test_r1_mutacao_and_or_espacos_nao_contam_como_maiusculas():
    # Espaço não tem caixa; força de 'A  ' = 1.
    # 'AA' força 2 deve vencer 'A  ' (1) em qualquer caso correto.
    result = Strongest_Extension("K", ["A  ", "AA"])
    assert result == "K.AA"


def test_r1_mutacao_and_or_simbolo_nao_alfa_com_caixa_nao_contado_como_forca():
    # Mistura: 'Ⅹ' (roman numeral ten, isupper True, isalpha False).
    # Correto: 'Ⅹa' = 0 - 1 = -1 ; 'b' = -1 -> empate, vence o primeiro.
    # Mutado (or): 'Ⅹa' = 1 - 1 = 0 -> vence 'b'.
    result = Strongest_Extension("K", ["b", "Ⅹa"])
    assert result == "K.b"


def test_r1_mutacao_and_or_roman_numeral_sozinho_forca_zero():
    # Correto: 'Ⅻ' força 0 ; 'b' força -1 -> 'Ⅻ'
    # Mutado (or): 'Ⅻ' força 1 -> ainda 'Ⅻ' (não discrimina sozinho),
    # por isso comparamos com 'A' (força 1) e ordem que expõe empate.
    result = Strongest_Extension("K", ["A", "Ⅻ"])
    # Correto: 'A' = 1 ; 'Ⅻ' = 0 -> 'A'
    # Mutado: 'A' = 1 ; 'Ⅻ' = 1 -> empate -> 'A' (mesma saída)
    assert result == "K.A"


def test_r1_mutacao_and_or_roman_numeral_empata_quando_deveria_perder():
    # Correto: 'Ⅻ' força 0 ; 'AB' força 2 ; 'Ⅻ' vem primeiro -> 'AB' vence.
    # Mutado (or): 'Ⅻ' força 1 ; ainda 'AB' vence (2 > 1).
    # Com 'AB' e 'Ⅻ' + 'ABC' (força 3) não discrimina; usamos:
    # ['ABC', 'Ⅻ'] : correto 'ABC' (3) ; mutado 'ABC' (3) ... não discrimina.
    # Discriminante real: ['Ⅻa', 'b'] correto = 'b'?  'Ⅻa' = -1, 'b' = -1 -> 'Ⅻa'
    # Mutado: 'Ⅻa' = 0 -> 'Ⅻa' (mesma). Usamos ['b', 'Ⅻa'] -> correto 'b' ;
    # mutado 'Ⅻa' (0 > -1) -> discrimina.
    result = Strongest_Extension("K", ["b", "Ⅻa"])
    assert result == "K.b"


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import Strongest_Extension


def test_r1_and_estrito_caractere_maiusculo_nao_alfabetico_nao_conta():
    # Correto: 'Ⅻ' conta 0 (não é alfabético) ; 'A' conta +1.
    # Ordem ['Ⅻ', 'A']: correto -> 'A' (1 > 0)
    # Mutado (or): 'Ⅻ' conta +1 -> empate, primeiro vence -> 'Ⅻ'
    result = Strongest_Extension("K", ["Ⅻ", "A"])
    assert result == "K.A"




def test_r1_and_estrito_mistura_numeral_romano_e_letra_minuscula():
    # Correto: 'Ⅻa' = 0 - 1 = -1 ; 'b' = -1 -> empate, vence 'Ⅻa'
    # Mutado (or): 'Ⅻa' = 1 - 1 = 0 > -1 -> 'Ⅻa' vence... e 'Ⅻa' é o primeiro,
    # então invertemos a ordem para expor a diferença:
    # Correto: ['b', 'Ⅻa'] -> 'b' (empate, primeiro)
    # Mutado: 'Ⅻa' = 0 > -1 -> 'Ⅻa'
    result = Strongest_Extension("K", ["b", "Ⅻa"])
    assert result == "K.b"


def test_r1_and_estrito_numeral_romano_nao_eleva_forca_acima_de_letra():
    # Correto: 'Ⅻ' = 0 ; 'AB' = 2 ; ordem ['Ⅻ', 'AB'] -> 'AB'
    # Mutado (or): 'Ⅻ' = 1 ; 'AB' = 2 -> 'AB' ainda vence (não discrimina)
    # Usamos ['Ⅻ', 'A'] já coberto; aqui usamos quatro numerais para somar força:
    # Correto: 'ⅫⅫⅫ' = 0 ; 'A' = 1 -> 'A'
    # Mutado (or): 'ⅫⅫⅫ' = 3 -> 'ⅫⅫⅫ'
    result = Strongest_Extension("K", ["ⅫⅫⅫ", "A"])
    assert result == "K.A"


def test_r1_and_estrito_numeral_romano_isolado_nao_vence_letra_maiuscula_unica():
    # Correto: 'Ⅻ' = 0 ; 'Z' = 1 -> 'Z'
    # Mutado (or): 'Ⅻ' = 1 ; empate com 'Z', primeiro vence -> 'Ⅻ'
    result = Strongest_Extension("K", ["Ⅻ", "Z"])
    assert result == "K.Z"
