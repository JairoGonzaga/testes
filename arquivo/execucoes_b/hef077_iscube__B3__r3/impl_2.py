def iscube(a):
    # Estratégia alternativa: busca binária sobre a raiz cúbica inteira,
    # em vez de calcular round(abs(a) ** (1/3)) e verificar.
    # Valores negativos são tratados pela simetria: (-n)^3 = -(n^3).
    if a == 0:
        return True

    target = abs(a)
    lo, hi = 0, target  # a raiz cúbica de |a| está em [0, |a|] para |a| >= 1
    while lo <= hi:
        mid = (lo + hi) // 2
        cube = mid * mid * mid
        if cube == target:
            return True
        if cube < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
