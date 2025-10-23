import json
import os
import re
import subprocess
import sys
from datetime import datetime
from typing import Any, Dict


def run_cpp_program(executable: str, threads: int = 1, chunk_size: int = 1000) -> Dict[str, Any]:
    """Ejecuta un programa C++ y extrae los resultados"""
    try:
        cmd = [f"./primes/{executable}", str(threads), str(chunk_size)]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
        output = result.stdout

        # Extraer tiempo y número de primos
        time_match = re.search(r"Tiempo: ([\d.]+) segundos", output)
        primes_match = re.search(r"Primos encontrados: (\d+)", output)

        if time_match and primes_match:
            return {
                "time": float(time_match.group(1)),
                "primes": int(primes_match.group(1)),
                "success": True,
                "output": output
            }
        else:
            return {"success": False, "error": "No se pudo parsear la salida", "output": output}
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Timeout"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def run_python_program(threads: int = 1, parallel: bool = True) -> Dict[str, Any]:
    """Ejecuta el programa Python con Numba"""
    try:
        mode = "parallel" if parallel else "serial"
        cmd = ["python3", "primes/primes_numba.py", str(threads), mode]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
        output = result.stdout

        # Extraer tiempo y número de primos
        time_match = re.search(r"Tiempo: ([\d.]+) segundos", output)
        primes_match = re.search(r"Primos encontrados: (\d+)", output)

        if time_match and primes_match:
            return {
                "time": float(time_match.group(1)),
                "primes": int(primes_match.group(1)),
                "success": True,
                "output": output
            }
        else:
            return {"success": False, "error": "No se pudo parsear la salida", "output": output}
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Timeout"}
    except Exception as e:
        return {"success": False, "error": str(e)}

def benchmark_strong_scaling() -> Dict[str, Any]:
    """
    Escalabilidad fuerte: tamaño fijo del problema, variar número de threads
    """
    print("=" * 60)
    print("BENCHMARKING: Escalabilidad Fuerte")
    print("=" * 60)

    thread_counts = [1, 2, 4, 8]
    chunk_sizes = [100, 1000, 10000]
    schedules = ["static", "dynamic", "guided"]

    results = {
        "test_type": "strong_scaling",
        "timestamp": datetime.now().isoformat(),
        "serial": {},
        "openmp": {},
        "numba": {}
    }

    # 1. Ejecutar versión serial (referencia)
    print("\n[1/4] Ejecutando versión serial...")
    serial_result = run_cpp_program("main_serial")
    if serial_result["success"]:
        results["serial"] = serial_result
        print(f"  ✓ Tiempo: {serial_result['time']:.2f}s, Primos: {serial_result['primes']}")
    else:
        print(f"  ✗ Error: {serial_result.get('error', 'Unknown')}")

    # 2. Ejecutar versiones OpenMP
    print("\n[2/4] Ejecutando versiones OpenMP...")
    for schedule in schedules:
        results["openmp"][schedule] = {}
        for chunk_size in chunk_sizes:
            results["openmp"][schedule][chunk_size] = {}
            for threads in thread_counts:
                print(f"  Testing {schedule} (chunk={chunk_size}, threads={threads})...", end=" ")
                result = run_cpp_program(f"main_omp_{schedule}", threads, chunk_size)
                if result["success"]:
                    results["openmp"][schedule][chunk_size][threads] = result
                    speedup = results["serial"]["time"] / result["time"] if results["serial"].get("time") else 0
                    efficiency = speedup / threads if threads > 0 else 0
                    print(f"✓ {result['time']:.2f}s (Speedup: {speedup:.2f}x, Eficiencia: {efficiency:.2%})")
                else:
                    results["openmp"][schedule][chunk_size][threads] = result
                    print(f"✗ {result.get('error', 'Unknown')}")

    # 3. Ejecutar Numba serial
    print("\n[3/4] Ejecutando Numba serial...")
    numba_serial = run_python_program(threads=1, parallel=False)
    if numba_serial["success"]:
        results["numba"]["serial"] = numba_serial
        print(f"  ✓ Tiempo: {numba_serial['time']:.2f}s, Primos: {numba_serial['primes']}")
    else:
        print(f"  ✗ Error: {numba_serial.get('error', 'Unknown')}")

    # 4. Ejecutar Numba paralelo
    print("\n[4/4] Ejecutando Numba paralelo...")
    results["numba"]["parallel"] = {}
    for threads in thread_counts:
        print(f"  Testing threads={threads}...", end=" ")
        result = run_python_program(threads=threads, parallel=True)
        if result["success"]:
            results["numba"]["parallel"][threads] = result
            if "serial" in results["numba"] and results["numba"]["serial"]["success"]:
                speedup = results["numba"]["serial"]["time"] / result["time"]
                efficiency = speedup / threads
                print(f"✓ {result['time']:.2f}s (Speedup: {speedup:.2f}x, Eficiencia: {efficiency:.2%})")
            else:
                print(f"✓ {result['time']:.2f}s")
        else:
            results["numba"]["parallel"][threads] = result
            print(f"✗ {result.get('error', 'Unknown')}")

    return results

def benchmark_weak_scaling() -> Dict[str, str]:
    """
    Escalabilidad débil: tamaño del problema crece con número de threads
    Tamaño base: 50M por thread
    """
    print("\n" + "=" * 60)
    print("BENCHMARKING: Escalabilidad Débil")
    print("=" * 60)

    # Para escalabilidad débil, necesitaríamos modificar los programas
    # para aceptar un límite variable. Por ahora, esto queda como tarea futura
    print("\nNOTA: La escalabilidad débil requiere modificar los programas")
    print("para aceptar diferentes límites. Se recomienda implementar esto")
    print("como parte del análisis más detallado.")

    return {"test_type": "weak_scaling", "note": "Not implemented yet"}

def save_results(results: Dict[str, Any], filename: str = "results/benchmark_results.json") -> None:
    """Guarda los resultados en un archivo JSON"""
    os.makedirs("results", exist_ok=True)
    with open(filename, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n✓ Resultados guardados en: {filename}")

def main() -> None:
    # Verificar que los ejecutables existan
    executables: list[str] = ["main_serial", "main_omp_static", "main_omp_dynamic", "main_omp_guided"]
    missing: list[str] = [exe for exe in executables if not os.path.exists(f"primes/{exe}")]

    if missing:
        print("ERROR: Los siguientes ejecutables no existen:")
        for exe in missing:
            print(f"  - primes/{exe}")
        print("\nEjecuta 'make' en la carpeta primes/ primero.")
        sys.exit(1)

    # Ejecutar benchmarks
    print("Iniciando benchmarking...")
    print("ADVERTENCIA: Esto puede tomar varios minutos o incluso horas.\n")

    strong_results: Dict[str, Any] = benchmark_strong_scaling()
    save_results(strong_results, "results/strong_scaling.json")

    # weak_results = benchmark_weak_scaling()
    # save_results(weak_results, "results/weak_scaling.json")

    print("\n" + "=" * 60)
    print("BENCHMARKING COMPLETADO")
    print("=" * 60)

if __name__ == "__main__":
    main()
