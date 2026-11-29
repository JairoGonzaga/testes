def unique_digits(x):
    # Exemplos resolvidos à mão:
    # [15, 33, 1422, 1]: 15 tem dígitos 1,5 (sem par) -> entra;
    #   33 tem 3,3 (sem par) -> entra; 1422 tem 4 e 2 -> sai; 1 -> entra.
    #   Ordenado: [1, 15, 33]
    # [152, 323, 1422, 10]: 152 tem 2; 323 tem 2; 1422 tem 4,2; 10 tem 0.
    #   Nenhum sobra -> []
    # [] -> []
    def has_even_digit(n):
        return any(int(d) % 2 == 0 for d in str(n))

    return sorted(n for n in x if not has_even_digit(n))
