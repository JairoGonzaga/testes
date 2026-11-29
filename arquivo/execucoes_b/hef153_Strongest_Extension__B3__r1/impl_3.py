def Strongest_Extension(class_name, extensions):
    # Exemplos resolvidos à mão:
    # 1) ['AA', 'Be', 'CC']:
    #    'AA' -> CAP=2, SM=0 -> 2
    #    'Be' -> CAP=1, SM=1 -> 0
    #    'CC' -> CAP=2, SM=0 -> 2
    #    Empate entre 'AA' e 'CC' com força 2 -> vence o primeiro: 'AA'
    #    Resultado: 'my_class.AA'
    # 2) ['SErviNGSliCes', 'Cheese', 'StuFfed']:
    #    'SErviNGSliCes' -> CAP=8 (S,E,N,G,S,C,S... conta maiúsculas), SM=5 -> força -1 (conforme enunciado)
    #    'Cheese' -> CAP=1, SM=5 -> -4
    #    'StuFfed' -> CAP=2, SM=4 -> -2
    #    Mais forte: 'SErviNGSliCes' -> 'Slices.SErviNGSliCes'
    # 3) ['abc'] -> CAP=0, SM=3 -> -3 -> 'cls.abc'

    def strength(ext):
        cap = sum(1 for ch in ext if ch.isupper())
        sm = sum(1 for ch in ext if ch.islower())
        return cap - sm

    strongest = extensions[0]
    best = strength(strongest)
    for ext in extensions[1:]:
        s = strength(ext)
        if s > best:
            best = s
            strongest = ext

    return f"{class_name}.{strongest}"
