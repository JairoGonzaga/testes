def cycpattern_check(a , b):
    """You are given 2 words. You need to return True if the second word or any of its rotations is a substring in the first word
    cycpattern_check("abcd","abd") => False
    cycpattern_check("hello","ell") => True
    cycpattern_check("whassup","psus") => False
    cycpattern_check("abab","baa") => True
    cycpattern_check("efef","eeff") => False
    cycpattern_check("himenss","simen") => True

    """
    # Estratégia alternativa: em vez de gerar rotações explicitamente,
    # verifica-se se b ocorre como substring em a+a (todas as rotações de b
    # aparecem como substring de b+b), usando a janela deslizante sobre b+b.
    n = len(b)
    if n == 0:
        return True
    doubled = b + b
    # Cada rotação de b corresponde a uma janela de tamanho n em b+b.
    for start in range(n):
        rotation = doubled[start:start + n]
        if rotation in a:
            return True
    return False
