#include <iostream>
#include <chrono>
#include <omp.h>

bool is_prime(int n) {
    if (n < 2) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;

    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) {
            return false;
        }
    }
    return true;
}

int main(int argc, char* argv[]) {
    int limit = 400000000;  // Buscar primos hasta 400 millones
    int num_threads = (argc > 1) ? atoi(argv[1]) : 4;
    int chunk_size = (argc > 2) ? atoi(argv[2]) : 1000;
    int count = 0;

    omp_set_num_threads(num_threads);

    // Iniciar medición de tiempo
    auto start = std::chrono::high_resolution_clock::now();

    // Algoritmo paralelo con schedule dynamic
    #pragma omp parallel for schedule(dynamic, chunk_size) reduction(+:count)
    for (int n = 2; n < limit; n++) {
        if (is_prime(n)) {
            count++;
        }
    }

    // Terminar medición de tiempo
    auto end = std::chrono::high_resolution_clock::now();

    // Calcular duración
    std::chrono::duration<double> duration = end - start;

    // Mostrar resultados
    std::cout << "=== OpenMP Dynamic Schedule ===" << std::endl;
    std::cout << "Threads: " << num_threads << std::endl;
    std::cout << "Chunk size: " << chunk_size << std::endl;
    std::cout << "Rango: 2 a " << limit << std::endl;
    std::cout << "Primos encontrados: " << count << std::endl;
    std::cout << "Tiempo: " << duration.count() << " segundos" << std::endl;
    std::cout << "Speedup: N/A (comparar con serial)" << std::endl;

    return 0;
}
