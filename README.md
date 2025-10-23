# Tarea 1 - IIC3533 Computación de Alto Rendimiento

**Pontificia Universidad Católica de Chile**
**Escuela de Ingeniería - Departamento de Ciencia de la Computación**
**Semestre: 2025-2**

## Información General

- **Fecha de publicación:** Martes 30 de Septiembre de 2025
- **Plazo de Entrega:** 28 de Octubre de 2025
- **Modalidad:** Grupos de 3 o 4 personas
- **Entregable:** Informe con desarrollo de la actividad

## Descripción de la Tarea

### 1. OpenMP [60pts]

#### (a) Código Base
En la carpeta `primes` se encuentra un código serial que cuenta la cantidad de números primos hasta un cierto número.
- Compilar y ejecutar el programa
- Usar los resultados como referencia

#### (b) Paralelización con OpenMP [15pts]
Paralelizar el código y medir tiempos de ejecución usando `std::chrono` para distintas estrategias:
- Utilizar `#pragma omp for` con distintos `schedule` y `chunksize`

#### (c) Implementación en Python con Numba [10pts]
Implementar el código en Python y acelerar mediante el uso de la librería Numba

#### (d) Gráfico de Tiempo vs Procesadores [5pts]
Presentar los resultados en un gráfico de tiempo vs número de procesadores, incluyendo:
- Resultados de OpenMP
- Resultados de Numba

#### (e) Speedup y Eficiencia [15pts]
- Graficar Speedup vs número de procesadores
- Graficar Eficiencia vs número de procesadores
- Comentar los resultados

#### (f) Análisis de Escalabilidad [15pts]
- Identificar y argumentar cuál es la mejor estrategia para paralelizar este problema
- Estudiar la escalabilidad débil y fuerte
- Presentar los resultados mediante gráficos

## Requisitos Importantes

- **Número máximo:** Debe ser de al menos **400.000.000**
- Es importante que el problema tenga un tamaño significativo

## Estructura del Proyecto

```
T1/
├── README.md                   # Este archivo
├── tarea01.pdf                 # Enunciado de la tarea
├── requirements.txt            # Dependencias de Python
├── run_all.sh                  # Script para ejecutar todo automáticamente
├── benchmark.py                # Script de benchmarking
├── plot_results.py             # Script para generar gráficos
├── primes/
│   ├── main.cpp                # Código serial original
│   ├── main_omp_static.cpp     # Versión OpenMP con static schedule
│   ├── main_omp_dynamic.cpp    # Versión OpenMP con dynamic schedule
│   ├── main_omp_guided.cpp     # Versión OpenMP con guided schedule
│   ├── primes_numba.py         # Versión Python con Numba
│   └── Makefile                # Para compilar los programas C++
└── results/
    ├── strong_scaling.json     # Resultados del benchmarking
    ├── summary.txt             # Reporte resumen
    └── plots/
        ├── execution_time.png  # Gráfico tiempo vs threads
        ├── speedup.png         # Gráfico speedup vs threads
        ├── efficiency.png      # Gráfico eficiencia vs threads
        └── best_comparison.png # Comparación de mejores estrategias
```

## Requisitos Previos

### Software necesario:
- **C++ Compiler** con soporte OpenMP (g++ o clang++)
- **Python 3.8+**
- **pip** (para instalar dependencias de Python)

### Bibliotecas de Python:
- numba >= 0.56.0
- numpy >= 1.21.0
- matplotlib >= 3.5.0

## Instalación

### 1. Instalar dependencias de Python:
```bash
pip3 install -r requirements.txt
```

### 2. Compilar programas C++:
```bash
cd primes
make all
cd ..
```

## Uso

### Opción 1: Ejecutar todo automáticamente (Recomendado)

```bash
./run_all.sh
```

Este script:
1. Compila todos los programas C++
2. Verifica las dependencias de Python
3. Ejecuta todos los benchmarks
4. Genera todos los gráficos y reportes

⚠️ **Advertencia:** El proceso completo puede tomar varios minutos u horas dependiendo de tu hardware.

### Opción 2: Ejecución manual

#### Ejecutar programas individuales:

**Versión Serial:**
```bash
./primes/main_serial
```

**Versiones OpenMP:**
```bash
./primes/main_omp_static <threads> <chunk_size>
./primes/main_omp_dynamic <threads> <chunk_size>
./primes/main_omp_guided <threads> <chunk_size>
```

Ejemplo con 4 threads y chunk size de 1000:
```bash
./primes/main_omp_static 4 1000
```

**Versión Python con Numba:**
```bash
python3 primes/primes_numba.py <threads> <parallel|serial>
```

Ejemplo:
```bash
python3 primes/primes_numba.py 4 parallel
```

#### Ejecutar benchmarks:
```bash
python3 benchmark.py
```

#### Generar gráficos:
```bash
python3 plot_results.py
```

## Métricas a Evaluar

1. **Tiempo de ejecución** para diferentes configuraciones
2. **Speedup**: S(p) = T(1) / T(p)
3. **Eficiencia**: E(p) = S(p) / p
4. **Escalabilidad fuerte**: Problema de tamaño fijo, variando número de procesadores
5. **Escalabilidad débil**: Tamaño del problema crece proporcionalmente con el número de procesadores

## Estrategias de Schedule Implementadas

### OpenMP:
- **static** (con diferentes chunksizes: 100, 1000, 10000)
  - Divide iteraciones en bloques de tamaño fijo
  - Buen rendimiento cuando el trabajo es uniforme

- **dynamic** (con diferentes chunksizes: 100, 1000, 10000)
  - Asigna bloques dinámicamente
  - Mejor balance de carga para trabajo irregular

- **guided** (con diferentes chunksizes: 100, 1000, 10000)
  - Bloques que disminuyen de tamaño exponencialmente
  - Compromiso entre static y dynamic

### Numba:
- Paralelización automática con `prange`
- Compilación JIT (Just-In-Time)

## Resultados Esperados

Los gráficos generados incluirán:

1. **execution_time.png**: Tiempo de ejecución vs número de threads
   - Muestra cómo disminuye el tiempo al aumentar threads
   - Compara todas las estrategias

2. **speedup.png**: Speedup vs número de threads
   - Speedup ideal es lineal (línea de 45°)
   - Muestra eficiencia de la paralelización

3. **efficiency.png**: Eficiencia vs número de threads
   - Eficiencia ideal es 100%
   - Muestra qué tan bien se utilizan los recursos

4. **best_comparison.png**: Comparación de mejores configuraciones
   - Lado a lado: tiempo y speedup
   - Solo mejores configuraciones de cada estrategia

## Análisis Sugerido

Al analizar los resultados, considere:

1. **¿Por qué algunos schedules funcionan mejor?**
   - Distribución irregular de números primos
   - Los números más grandes tardan más en verificar
   - Balance de carga vs overhead de sincronización

2. **¿Cómo afecta el chunk size?**
   - Chunk pequeño: mejor balance, más overhead
   - Chunk grande: menos overhead, peor balance

3. **¿Cómo escala la solución?**
   - Speedup cercano a lineal indica buena escalabilidad
   - Eficiencia > 80% generalmente se considera buena

4. **¿Comparación OpenMP vs Numba?**
   - Facilidad de implementación
   - Performance absoluto
   - Portabilidad

## Troubleshooting

### Error: "command not found: g++"
Instale un compilador de C++:
- **macOS**: `xcode-select --install`
- **Linux**: `sudo apt-get install build-essential`

### Error: "cannot find -lgomp"
OpenMP no está instalado:
- **macOS**: `brew install libomp`
- **Linux**: Ya debería estar incluido en gcc

### Error: "No module named 'numba'"
Instale las dependencias de Python:
```bash
pip3 install -r requirements.txt
```

### El programa es muy lento
- El conteo hasta 400 millones puede tomar tiempo
- En versión serial puede tomar 30+ minutos dependiendo del hardware
- Considere probar primero con un límite menor (ej: 10.000.000) para verificar que todo funciona

## Referencias

- [OpenMP API Specification](https://www.openmp.org/specifications/)
- [Numba Documentation](https://numba.readthedocs.io/)
- Material del curso IIC3533

## Autores

[Agregar nombres del grupo aquí]

## Licencia

Este proyecto es para fines educativos como parte del curso IIC3533.
