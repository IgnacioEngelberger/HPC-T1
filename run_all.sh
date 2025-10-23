#!/bin/bash
# Script para ejecutar todos los pasos de la tarea automáticamente

set -e  # Exit on error

echo "======================================================================"
echo "TAREA 1 - Computación de Alto Rendimiento"
echo "Conteo de Números Primos - Paralelización con OpenMP y Numba"
echo "======================================================================"
echo ""

# 1. Compilar programas C++
echo "[1/4] Compilando programas C++..."
cd primes
make clean
make all
cd ..
echo "✓ Compilación completada"
echo ""

# 2. Verificar dependencias de Python
echo "[2/4] Verificando dependencias de Python..."
if ! python3 -c "import numba" 2>/dev/null; then
    echo "⚠ Numba no está instalado. Instalando dependencias..."
    pip3 install -r requirements.txt
else
    echo "✓ Todas las dependencias de Python están instaladas"
fi
echo ""

# 3. Ejecutar benchmarks
echo "[3/4] Ejecutando benchmarks..."
echo "⚠ ADVERTENCIA: Esto puede tomar varios minutos o incluso horas"
echo "   dependiendo de tu hardware."
echo ""
read -p "¿Deseas continuar? (y/n): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Ejecución cancelada."
    exit 0
fi

python3 benchmark.py
echo "✓ Benchmarks completados"
echo ""

# 4. Generar gráficos
echo "[4/4] Generando gráficos..."
python3 plot_results.py
echo "✓ Gráficos generados"
echo ""

echo "======================================================================"
echo "PROCESO COMPLETADO"
echo "======================================================================"
echo ""
echo "Resultados disponibles en:"
echo "  - results/strong_scaling.json (datos raw)"
echo "  - results/plots/*.png (gráficos)"
echo "  - results/summary.txt (reporte resumen)"
echo ""
echo "Para ver el reporte:"
echo "  cat results/summary.txt"
echo ""
