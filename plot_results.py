import json
import os
import sys
from typing import Any, Dict

import matplotlib.pyplot as plt


def load_results(filename: str = "results/strong_scaling.json") -> Dict[str, Any]:
    """Carga los resultados desde un archivo JSON"""
    with open(filename, "r") as f:
        return json.load(f)

def plot_execution_time(results: Dict[str, Any], output_dir: str = "results/plots") -> None:
    """
    Gráfico de Tiempo de Ejecución vs Número de Threads
    """
    os.makedirs(output_dir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(12, 8))

    serial_time = results["serial"]["time"]

    # Preparar datos para OpenMP
    schedules = ["static", "dynamic", "guided"]
    colors = {"static": "blue", "dynamic": "green", "guided": "red"}
    markers = {100: "o", 1000: "s", 10000: "^"}

    # Plotear OpenMP
    for schedule in schedules:
        for chunk_size in [100, 1000, 10000]:
            if str(chunk_size) in results["openmp"][schedule]:
                threads_list = []
                times_list = []

                for threads_str, data in results["openmp"][schedule][str(chunk_size)].items():
                    if data.get("success"):
                        threads_list.append(int(threads_str))
                        times_list.append(data["time"])

                if threads_list:
                    # Ordenar por número de threads
                    sorted_data = sorted(zip(threads_list, times_list))
                    threads_list, times_list = zip(*sorted_data)

                    ax.plot(threads_list, times_list,
                           marker=markers[chunk_size],
                           color=colors[schedule],
                           label=f"OpenMP {schedule} (chunk={chunk_size})",
                           linewidth=2, markersize=8)

    # Plotear Numba
    if "parallel" in results["numba"]:
        threads_list = []
        times_list = []

        for threads_str, data in results["numba"]["parallel"].items():
            if data.get("success"):
                threads_list.append(int(threads_str))
                times_list.append(data["time"])

        if threads_list:
            sorted_data = sorted(zip(threads_list, times_list))
            threads_list, times_list = zip(*sorted_data)

            ax.plot(threads_list, times_list,
                   marker="D", color="purple",
                   label="Numba Parallel",
                   linewidth=2, markersize=8)

    # Línea de referencia serial
    ax.axhline(y=serial_time, color='black', linestyle='--',
               label=f"Serial (C++): {serial_time:.2f}s", linewidth=2)

    ax.set_xlabel("Número de Threads", fontsize=12)
    ax.set_ylabel("Tiempo de Ejecución (segundos)", fontsize=12)
    ax.set_title("Tiempo de Ejecución vs Número de Threads", fontsize=14, fontweight='bold')
    ax.legend(loc='best', fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.set_xticks([1, 2, 4, 8])

    plt.tight_layout()
    plt.savefig(f"{output_dir}/execution_time.png", dpi=300)
    print(f"✓ Gráfico guardado: {output_dir}/execution_time.png")
    plt.close()

def plot_speedup(results: Dict[str, Any], output_dir: str = "results/plots") -> None:
    """
    Gráfico de Speedup vs Número de Threads
    """
    os.makedirs(output_dir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(12, 8))

    serial_time = results["serial"]["time"]

    # Preparar datos para OpenMP
    schedules = ["static", "dynamic", "guided"]
    colors = {"static": "blue", "dynamic": "green", "guided": "red"}
    markers = {100: "o", 1000: "s", 10000: "^"}

    # Plotear OpenMP
    for schedule in schedules:
        for chunk_size in [100, 1000, 10000]:
            if str(chunk_size) in results["openmp"][schedule]:
                threads_list = []
                speedup_list = []

                for threads_str, data in results["openmp"][schedule][str(chunk_size)].items():
                    if data.get("success"):
                        threads = int(threads_str)
                        speedup = serial_time / data["time"]
                        threads_list.append(threads)
                        speedup_list.append(speedup)

                if threads_list:
                    sorted_data = sorted(zip(threads_list, speedup_list))
                    threads_list, speedup_list = zip(*sorted_data)

                    ax.plot(threads_list, speedup_list,
                           marker=markers[chunk_size],
                           color=colors[schedule],
                           label=f"OpenMP {schedule} (chunk={chunk_size})",
                           linewidth=2, markersize=8)

    # Plotear Numba
    if "parallel" in results["numba"]:
        threads_list = []
        speedup_list = []

        # Usar tiempo serial de C++ como referencia
        for threads_str, data in results["numba"]["parallel"].items():
            if data.get("success"):
                threads = int(threads_str)
                speedup = serial_time / data["time"]
                threads_list.append(threads)
                speedup_list.append(speedup)

        if threads_list:
            sorted_data = sorted(zip(threads_list, speedup_list))
            threads_list, speedup_list = zip(*sorted_data)

            ax.plot(threads_list, speedup_list,
                   marker="D", color="purple",
                   label="Numba Parallel",
                   linewidth=2, markersize=8)

    # Línea de speedup ideal (lineal)
    max_threads = 8
    ax.plot([1, max_threads], [1, max_threads],
           color='black', linestyle='--',
           label="Speedup Ideal (Lineal)", linewidth=2)

    ax.set_xlabel("Número de Threads", fontsize=12)
    ax.set_ylabel("Speedup", fontsize=12)
    ax.set_title("Speedup vs Número de Threads", fontsize=14, fontweight='bold')
    ax.legend(loc='best', fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.set_xticks([1, 2, 4, 8])

    plt.tight_layout()
    plt.savefig(f"{output_dir}/speedup.png", dpi=300)
    print(f"✓ Gráfico guardado: {output_dir}/speedup.png")
    plt.close()

def plot_efficiency(results: Dict[str, Any], output_dir: str = "results/plots") -> None:
    """
    Gráfico de Eficiencia vs Número de Threads
    """
    os.makedirs(output_dir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(12, 8))

    serial_time = results["serial"]["time"]

    # Preparar datos para OpenMP
    schedules = ["static", "dynamic", "guided"]
    colors = {"static": "blue", "dynamic": "green", "guided": "red"}
    markers = {100: "o", 1000: "s", 10000: "^"}

    # Plotear OpenMP
    for schedule in schedules:
        for chunk_size in [100, 1000, 10000]:
            if str(chunk_size) in results["openmp"][schedule]:
                threads_list = []
                efficiency_list = []

                for threads_str, data in results["openmp"][schedule][str(chunk_size)].items():
                    if data.get("success"):
                        threads = int(threads_str)
                        speedup = serial_time / data["time"]
                        efficiency = speedup / threads
                        threads_list.append(threads)
                        efficiency_list.append(efficiency * 100)  # Convertir a porcentaje

                if threads_list:
                    sorted_data = sorted(zip(threads_list, efficiency_list))
                    threads_list, efficiency_list = zip(*sorted_data)

                    ax.plot(threads_list, efficiency_list,
                           marker=markers[chunk_size],
                           color=colors[schedule],
                           label=f"OpenMP {schedule} (chunk={chunk_size})",
                           linewidth=2, markersize=8)

    # Plotear Numba
    if "parallel" in results["numba"]:
        threads_list = []
        efficiency_list = []

        for threads_str, data in results["numba"]["parallel"].items():
            if data.get("success"):
                threads = int(threads_str)
                speedup = serial_time / data["time"]
                efficiency = speedup / threads
                threads_list.append(threads)
                efficiency_list.append(efficiency * 100)

        if threads_list:
            sorted_data = sorted(zip(threads_list, efficiency_list))
            threads_list, efficiency_list = zip(*sorted_data)

            ax.plot(threads_list, efficiency_list,
                   marker="D", color="purple",
                   label="Numba Parallel",
                   linewidth=2, markersize=8)

    # Línea de eficiencia ideal (100%)
    ax.axhline(y=100, color='black', linestyle='--',
               label="Eficiencia Ideal (100%)", linewidth=2)

    ax.set_xlabel("Número de Threads", fontsize=12)
    ax.set_ylabel("Eficiencia (%)", fontsize=12)
    ax.set_title("Eficiencia vs Número de Threads", fontsize=14, fontweight='bold')
    ax.legend(loc='best', fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.set_xticks([1, 2, 4, 8])
    ax.set_ylim([0, 120])

    plt.tight_layout()
    plt.savefig(f"{output_dir}/efficiency.png", dpi=300)
    print(f"✓ Gráfico guardado: {output_dir}/efficiency.png")
    plt.close()

def plot_best_schedule_comparison(results: Dict[str, Any], output_dir: str = "results/plots") -> None:
    """
    Gráfico comparando las mejores configuraciones de cada estrategia
    """
    os.makedirs(output_dir, exist_ok=True)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    serial_time = results["serial"]["time"]

    # Para cada schedule, encontrar el mejor chunk_size
    best_configs = {}

    for schedule in ["static", "dynamic", "guided"]:
        best_time = float('inf')
        best_chunk = None

        for chunk_size in [100, 1000, 10000]:
            if str(chunk_size) in results["openmp"][schedule]:
                # Usar tiempo con 4 threads como referencia
                if "4" in results["openmp"][schedule][str(chunk_size)]:
                    data = results["openmp"][schedule][str(chunk_size)]["4"]
                    if data.get("success") and data["time"] < best_time:
                        best_time = data["time"]
                        best_chunk = chunk_size

        if best_chunk:
            best_configs[schedule] = best_chunk

    # Plotear comparación de tiempo
    colors = {"static": "blue", "dynamic": "green", "guided": "red", "numba": "purple"}

    for schedule in ["static", "dynamic", "guided"]:
        if schedule in best_configs:
            chunk_size = best_configs[schedule]
            threads_list = []
            times_list = []
            speedups_list = []

            for threads_str, data in results["openmp"][schedule][str(chunk_size)].items():
                if data.get("success"):
                    threads = int(threads_str)
                    threads_list.append(threads)
                    times_list.append(data["time"])
                    speedups_list.append(serial_time / data["time"])

            if threads_list:
                sorted_data = sorted(zip(threads_list, times_list, speedups_list))
                threads_list, times_list, speedups_list = zip(*sorted_data)

                ax1.plot(threads_list, times_list,
                        marker="o", color=colors[schedule],
                        label=f"{schedule} (chunk={chunk_size})",
                        linewidth=2, markersize=8)

                ax2.plot(threads_list, speedups_list,
                        marker="o", color=colors[schedule],
                        label=f"{schedule} (chunk={chunk_size})",
                        linewidth=2, markersize=8)

    # Agregar Numba
    if "parallel" in results["numba"]:
        threads_list = []
        times_list = []
        speedups_list = []

        for threads_str, data in results["numba"]["parallel"].items():
            if data.get("success"):
                threads = int(threads_str)
                threads_list.append(threads)
                times_list.append(data["time"])
                speedups_list.append(serial_time / data["time"])

        if threads_list:
            sorted_data = sorted(zip(threads_list, times_list, speedups_list))
            threads_list, times_list, speedups_list = zip(*sorted_data)

            ax1.plot(threads_list, times_list,
                    marker="D", color=colors["numba"],
                    label="Numba",
                    linewidth=2, markersize=8)

            ax2.plot(threads_list, speedups_list,
                    marker="D", color=colors["numba"],
                    label="Numba",
                    linewidth=2, markersize=8)

    # Configurar gráfico de tiempo
    ax1.axhline(y=serial_time, color='black', linestyle='--',
                label=f"Serial: {serial_time:.2f}s", linewidth=2)
    ax1.set_xlabel("Número de Threads", fontsize=12)
    ax1.set_ylabel("Tiempo (segundos)", fontsize=12)
    ax1.set_title("Mejores Configuraciones: Tiempo", fontsize=14, fontweight='bold')
    ax1.legend(loc='best', fontsize=10)
    ax1.grid(True, alpha=0.3)
    ax1.set_xticks([1, 2, 4, 8])

    # Configurar gráfico de speedup
    max_threads = 8
    ax2.plot([1, max_threads], [1, max_threads],
            color='black', linestyle='--',
            label="Speedup Ideal", linewidth=2)
    ax2.set_xlabel("Número de Threads", fontsize=12)
    ax2.set_ylabel("Speedup", fontsize=12)
    ax2.set_title("Mejores Configuraciones: Speedup", fontsize=14, fontweight='bold')
    ax2.legend(loc='best', fontsize=10)
    ax2.grid(True, alpha=0.3)
    ax2.set_xticks([1, 2, 4, 8])

    plt.tight_layout()
    plt.savefig(f"{output_dir}/best_comparison.png", dpi=300)
    print(f"✓ Gráfico guardado: {output_dir}/best_comparison.png")
    plt.close()

def generate_summary_report(results: Dict[str, Any], output_dir: str = "results") -> None:
    """
    Genera un reporte resumen en texto
    """
    os.makedirs(output_dir, exist_ok=True)

    with open(f"{output_dir}/summary.txt", "w") as f:
        f.write("=" * 70 + "\n")
        f.write("REPORTE DE RESULTADOS - TAREA 1\n")
        f.write("Conteo de Números Primos hasta 400,000,000\n")
        f.write("=" * 70 + "\n\n")

        # Resultados seriales
        f.write("1. RESULTADOS SERIALES\n")
        f.write("-" * 70 + "\n")
        serial_time = results["serial"]["time"]
        serial_primes = results["serial"]["primes"]
        f.write(f"Tiempo C++ Serial: {serial_time:.2f} segundos\n")
        f.write(f"Primos encontrados: {serial_primes:,}\n")

        if "serial" in results["numba"]:
            numba_time = results["numba"]["serial"]["time"]
            f.write(f"Tiempo Python Numba Serial: {numba_time:.2f} segundos\n")
            f.write(f"Ratio C++/Numba: {numba_time/serial_time:.2f}x\n")

        f.write("\n")

        # Mejores resultados por estrategia
        f.write("2. MEJORES RESULTADOS POR ESTRATEGIA (4 threads)\n")
        f.write("-" * 70 + "\n")

        for schedule in ["static", "dynamic", "guided"]:
            f.write(f"\n{schedule.upper()}:\n")
            best_time = float('inf')
            best_chunk = None

            for chunk_size in [100, 1000, 10000]:
                if str(chunk_size) in results["openmp"][schedule]:
                    if "4" in results["openmp"][schedule][str(chunk_size)]:
                        data = results["openmp"][schedule][str(chunk_size)]["4"]
                        if data.get("success"):
                            time = data["time"]
                            speedup = serial_time / time
                            efficiency = speedup / 4

                            f.write(f"  chunk={chunk_size:5d}: {time:7.2f}s | "
                                   f"Speedup: {speedup:5.2f}x | "
                                   f"Eficiencia: {efficiency:5.1%}\n")

                            if time < best_time:
                                best_time = time
                                best_chunk = chunk_size

            if best_chunk:
                f.write(f"  → MEJOR: chunk={best_chunk} con {best_time:.2f}s\n")

        # Numba
        if "parallel" in results["numba"] and "4" in results["numba"]["parallel"]:
            data = results["numba"]["parallel"]["4"]
            if data.get("success"):
                time = data["time"]
                speedup = serial_time / time
                efficiency = speedup / 4
                f.write(f"\nNUMBA:\n")
                f.write(f"  threads=4: {time:7.2f}s | "
                       f"Speedup: {speedup:5.2f}x | "
                       f"Eficiencia: {efficiency:5.1%}\n")

        f.write("\n")

        # Conclusiones
        f.write("3. OBSERVACIONES\n")
        f.write("-" * 70 + "\n")
        f.write("- La paralelización reduce significativamente el tiempo de ejecución\n")
        f.write("- El balance de carga es crítico debido a la distribución irregular\n")
        f.write("  de números primos\n")
        f.write("- Dynamic y guided schedules suelen funcionar mejor que static\n")
        f.write("- Chunk size pequeño mejora balance pero aumenta overhead\n")
        f.write("- Chunk size grande reduce overhead pero empeora balance\n")
        f.write("\n")

    print(f"✓ Reporte guardado: {output_dir}/summary.txt")

def main() -> None:
    if not os.path.exists("results/strong_scaling.json"):
        print("ERROR: No se encontró el archivo results/strong_scaling.json")
        print("Ejecuta primero: python3 benchmark.py")
        sys.exit(1)

    print("Cargando resultados...")
    results: Dict[str, Any] = load_results()

    print("\nGenerando gráficos...")
    plot_execution_time(results)
    plot_speedup(results)
    plot_efficiency(results)
    plot_best_schedule_comparison(results)

    print("\nGenerando reporte resumen...")
    generate_summary_report(results)

    print("\n" + "=" * 60)
    print("GRÁFICOS GENERADOS EXITOSAMENTE")
    print("=" * 60)
    print("\nArchivos generados:")
    print("  - results/plots/execution_time.png")
    print("  - results/plots/speedup.png")
    print("  - results/plots/efficiency.png")
    print("  - results/plots/best_comparison.png")
    print("  - results/summary.txt")

if __name__ == "__main__":
    main()
