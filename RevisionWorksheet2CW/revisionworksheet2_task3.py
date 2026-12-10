def is_prefect(n):
    positive_divisors = [i for i in range(1, n) if n % i == 0]
    return sum(positive_divisors) == n


print(is_prefect(28))
