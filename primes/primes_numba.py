import sys
import time

import numba
from numba import njit, prange


@njit
def is_prime(n: int) -> bool:
    """Verifica si un número es primo"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

@njit(parallel=True)
def count_primes_parallel(limit: int) -> int:
    """Cuenta números primos hasta limit usando paralelización de Numba"""
    count = 0
    for n in prange(2, limit):
        if is_prime(n):
            count += 1
    return count

@njit
def count_primes_serial(limit: int) -> int:
    """Cuenta números primos hasta limit de forma serial"""
    count = 0
    for n in range(2, limit):
        if is_prime(n):
            count += 1
    return count

def main() -> None:
    limit: int = 400000000  # Buscar primos hasta 400 millones
    num_threads: int = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    use_parallel: bool = sys.argv[2].lower() == 'parallel' if len(sys.argv) > 2 else True

    # Configurar número de threads para Numba
    numba.set_num_threads(num_threads)

    print(f"=== Python Numba {'Parallel' if use_parallel else 'Serial'} ===")
    print(f"Threads: {num_threads if use_parallel else 1}")
    print(f"Rango: 2 a {limit}")

    # Primer llamada para compilación JIT
    if use_parallel:
        _ = count_primes_parallel(100)
    else:
        _ = count_primes_serial(100)

    # Medición real
    start: float = time.time()

    if use_parallel:
        count: int = count_primes_parallel(limit)
    else:
        count: int = count_primes_serial(limit)

    end: float = time.time()
    duration: float = end - start

    print(f"Primos encontrados: {count}")
    print(f"Tiempo: {duration:.6f} segundos")

if __name__ == "__main__":
    main()
