# Makefile para compilar programas de conteo de primos

# Detectar sistema operativo y configurar rutas de OpenMP
UNAME_S := $(shell uname -s)

ifeq ($(UNAME_S),Darwin)
    # macOS
    CXX = clang++
    OPENMP_PATH = $(shell brew --prefix libomp 2>/dev/null || echo /opt/homebrew/opt/libomp)
    CXXFLAGS = -std=c++11 -O3 -Wall -I$(OPENMP_PATH)/include
    OMPFLAGS = -Xpreprocessor -fopenmp -L$(OPENMP_PATH)/lib -lomp
else
    # Linux
    CXX = g++
    CXXFLAGS = -std=c++11 -O3 -Wall
    OMPFLAGS = -fopenmp
endif

# Targets
SERIAL = main_serial
STATIC = main_omp_static
DYNAMIC = main_omp_dynamic
GUIDED = main_omp_guided

all: $(SERIAL) $(STATIC) $(DYNAMIC) $(GUIDED)

$(SERIAL): main.cpp
	$(CXX) $(CXXFLAGS) -o $(SERIAL) main.cpp

$(STATIC): main_omp_static.cpp
	$(CXX) $(CXXFLAGS) $(OMPFLAGS) -o $(STATIC) main_omp_static.cpp

$(DYNAMIC): main_omp_dynamic.cpp
	$(CXX) $(CXXFLAGS) $(OMPFLAGS) -o $(DYNAMIC) main_omp_dynamic.cpp

$(GUIDED): main_omp_guided.cpp
	$(CXX) $(CXXFLAGS) $(OMPFLAGS) -o $(GUIDED) main_omp_guided.cpp

clean:
	rm -f $(SERIAL) $(STATIC) $(DYNAMIC) $(GUIDED)

test_serial:
	./$(SERIAL)

test_static:
	./$(STATIC) 4 1000

test_dynamic:
	./$(DYNAMIC) 4 1000

test_guided:
	./$(GUIDED) 4 1000

.PHONY: all clean test_serial test_static test_dynamic test_guided
