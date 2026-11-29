# Exemplos resolvidos à mão:
# 1) 'AA': CAP=2, SM=0 -> força 2
#    'Be': CAP=1, SM=1 -> força 0
#    'CC': CAP=2, SM=0 -> força 2
#    Empate entre 'AA' e 'CC' em 2; vence o primeiro -> 'my_class.AA'
# 2) 'SErviNGSliCes': CAP=6 (S,E,N,G,S,C), SM=5 (e,r,v,i,i,l,e... ) -> conta correta: 
#    maiúsculas S,E,N,G,S,C = 6; minúsculas e,r,v,i,i,e,s,l = 8? Ver abaixo.
#    Contagem real de 'SErviNGSliCes': S E r v i N G S l i C e s
#    maiúsculas: S, E, N, G, S, C = 6; minúsculas: r, v, i, l, i, e, s = 7
#    força = 6 - 7 = -1  (confere com a docstring)
# 3) 'Cheese': CAP=1, SM=5 -> -4 ; 'StuFfed': CAP=2, SM=5 -> -3
#    Vencedor: 'SErviNGSliCes' (-1) -> 'Slices.SErviNGSliCes'


def Strongest_Extension(class_name, extensions):
    def strength(ext):
        cap = sum(1 for c in ext if c.isupper())
        sm = sum(1 for c in ext if c.islower())
        return cap - sm

    best = extensions[0]
    best_strength = strength(best)
    for ext in extensions[1:]:
        s = strength(ext)
        if s > best_strength:  # estritamente maior: empates ficam com o primeiro
            best = ext
            best_strength = s
    return f"{class_name}.{best}"
