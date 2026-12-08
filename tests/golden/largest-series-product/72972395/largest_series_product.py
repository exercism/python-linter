"""Find the largest product of consecutive digits."""


def largest_product(series, size):
    if size < 0:
        raise ValueError("span must not be negative")
    if size > len(series):
        raise ValueError("span must not exceed string length")
    if not series.isdigit() and series:
        raise ValueError("digits input must only contain digits")
    windows = [series[i:i + size] for i in range(len(series) - size + 1)]
    return max([eval("*".join(window) or "1") for window in windows] or [1])
