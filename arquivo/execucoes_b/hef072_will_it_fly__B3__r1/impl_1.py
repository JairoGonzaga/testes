def will_it_fly(q, w):
    balanced = q == q[::-1]
    return balanced and sum(q) <= w
