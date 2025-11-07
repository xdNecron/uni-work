import math
import time


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def generate_primitive_triples(limit):
    primitive_triples = set()
    m_limit = int(math.sqrt(limit)) + 1
    for m in range(2, m_limit):
        for k in range(1, m):
            if gcd(m, k) == 1 and (m - k) % 2 == 1:
                a = m*m - k*k
                b = 2*m*k
                c = m*m + k*k
                if a < limit and b < limit:
                    primitive_triples.add(tuple(sorted((a, b, c))))
    return primitive_triples


def generate_pythagorean_triples(limit):
    all_triples = set()
    primitives = generate_primitive_triples(limit)

    for a_p, b_p, c_p in primitives:
        j = 1
        while j * a_p < limit and j * b_p < limit:
            all_triples.add((j * a_p, j * b_p, j * c_p))
            j += 1

    return sorted(list(all_triples))


# Example usage:
limit = 1000
start = time.time()
triples = generate_pythagorean_triples(limit)
max_sum = 0
for triplet in triples:
    current_sum = sum(triplet)
    max_sum = max(max_sum, current_sum)
print("max_sum:", max_sum)
end = time.time()
print("time:", end-start)
