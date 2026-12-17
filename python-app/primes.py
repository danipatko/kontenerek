import time

def is_prime(number):
    if number < 2:
        return False

    return all(number % divisor for divisor in range(2, int(number ** 0.5) + 1))

def count_primes_for(seconds):
    deadline = time.monotonic() + seconds
    candidate, found = 2, 0

    while time.monotonic() < deadline:
        found += is_prime(candidate)
        candidate += 1

    return found
