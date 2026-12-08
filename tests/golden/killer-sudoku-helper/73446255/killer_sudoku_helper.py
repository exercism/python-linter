def combinations(target, size, exclude):
    """
    Generate all combinations of numbers that sum to a target value, with a specific size and excluding certain numbers.

    :param target: The target sum for the combinations.
    :param size: The number of elements in each combination.
    :param exclude: A set of numbers to exclude from the combinations.
    :return: A list of valid combinations that meet the criteria.
    """
    from itertools import combinations as itertools_combinations

    # Generate all possible combinations of numbers from 1 to 9
    possible_numbers = [num for num in range(1, 10) if num not in exclude]
    
    valid_combinations = []
    
    # Iterate through all combinations of the specified size
    for combo in itertools_combinations(possible_numbers, size):
        if sum(combo) == target:
            valid_combinations.append(list(combo))
    print(type(combo))
    
    return valid_combinations



print(combinations(10, 2, [1, 4]))