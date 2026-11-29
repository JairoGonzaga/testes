def _is_even_positive_quadruple_base(n):
    # Quatro inteiros pares positivos são 2*(x_i) com x_i >= 1.
    # Sua soma é 2*(x1+x2+x3+x4), com mínimo 2*4 = 8.
    # Logo n é representável se, e somente se, n é par e n >= 8.
    return n % 2 == 0 and n >= 8


def is_equal_to_sum_even(n):
    """Evaluate whether the given number n can be written as the sum of exactly 4 positive even numbers"""
    return _is_even_positive_quadruple_base(n)
