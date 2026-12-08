def sum_of_multiples(limit, multiples):

    def is_a_mult(x):
        return any([x % mult == 0 for mult in multiples if mult > 0])

    return sum([x for x in range(limit) if is_a_mult(x)])