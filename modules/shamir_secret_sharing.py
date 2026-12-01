from random import randint 
from math import gcd
from modules.prime_generator import primes_up_to

# create galois field order p (a field with a set {0,1,2,3,...,p-1} 
# under mod p operation)
PRIME = max(primes_up_to(1000))

# define k-1 degree Polynomial
def create_polynomial(secret, minimal):
    return [secret] + [randint(0,PRIME) for _ in range(minimal-1)]

# create shares
def create_shares(shares, polynomial):
    threshold = len(polynomial)
    # if k > n, raise an error
    if threshold > shares:
        raise ValueError("Pool secret would be irrecoverable.")
    points = []
    for x in range(1, shares + 1):
        value = sum(coefficient * x**power 
                    for power, coefficient in enumerate(polynomial))
        points.append((x, value % PRIME))
    return points

# modular inverse of a
# there exist a integer x such that a.x = 1 (mod m)
# the x uniquely exist if and only if gcd(a, m) = 1
# fermat little theorem case if gcd(a.m) = 1: a^(p-1) = a.a^(p-2) = 1 (mod p)

# this modular inverse implementation is not good since exponentiation is 
# computationally slow as the number bigger.
def _modular_inverse(number, divisor):
    if gcd(number, divisor) != 1:
        raise ValueError("the inverse is not found")
    return pow(number, divisor-2) % divisor

def _basis_polynomial(x, order, points):
    if order >= len(points):
        raise ValueError("order is exceeded the length of points")
    prod = 1
    denom = 1
    for i in range(len(points)):
        if i == order:
            continue
        else:
            prod *= (x-points[i])
            denom *= (points[order] - points[i])
    denom_mod_inverse = _modular_inverse(denom, PRIME)
    return (prod * denom_mod_inverse) % PRIME

def lagrange_interpolation(x, sample_points, sample_shares):
    interpolation_sum = sum( share * _basis_polynomial(x, i, sample_points) 
                            for i, share in enumerate(sample_shares)) % PRIME
    return interpolation_sum

def get_interpolation_coefficients(sample_points, sample_shares):
    n = len(sample_points)

    # Evaluate the existing interpolator at x = 0, 1, ..., n-1.
    values = [
        lagrange_interpolation(x, sample_points, sample_shares)
        for x in range(n)
    ]

    # Build a Vandermonde system: values[i] = sum(coeffs[j] * i**j)
    matrix = [
        [pow(x, j, PRIME) for j in range(n)] + [values[x]]
        for x in range(n)
    ]

    # Gaussian elimination modulo PRIME
    for col in range(n):
        pivot = next(
            (row for row in range(col, n) if matrix[row][col] % PRIME != 0),
            None,
        )
        if pivot is None:
            raise ValueError("Cannot determine unique coefficients")

        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]

        inv = pow(matrix[col][col], -1, PRIME)
        matrix[col] = [(v * inv) % PRIME for v in matrix[col]]

        for row in range(n):
            if row != col:
                factor = matrix[row][col]
                matrix[row] = [
                    (matrix[row][k] - factor * matrix[col][k]) % PRIME
                    for k in range(n + 1)
                ]

    return [matrix[i][n] for i in range(n) if matrix[i][n] != 0]
