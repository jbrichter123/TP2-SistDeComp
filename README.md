# TP 2 - Sistemas de Computación

## Descripción

Este trabajo práctico implementa una arquitectura en capas utilizando Python, C y ensamblador.

Se obtiene el índice GINI desde una API REST del Banco Mundial y se procesan los datos utilizando distintos niveles de abstracción.

---

## Arquitectura

Python → C → Assembly

- Python: consumo de API y visualización
- C: capa intermedia
- Assembly: procesamiento de datos

---

##  Funcionamiento

En primer lugar, Python consulta la API del Banco Mundial, luego se obtienen los valores del índice GINI para Argentina.
Los datos se envían a una función en C usando ctypes y posteriormente C delega el procesamiento en una rutina en Assembly.
Assembly realiza:
   - Conversión de float a entero (usando FPU)
   - Incremento del valor (+1)
Los resultados se devuelven a Python y finalmente se muestran y grafican los resultados

---

##  Detalles técnicos

### Python
- requests (API REST)
- ctypes (conexión con C)
- matplotlib (gráficos)

### C
- Manejo de arrays dinámicos
- Interfaz con Assembly
- Uso de punteros

### Assembly
- Uso del stack (`[ebp+8]`)
- Uso de FPU (`fld`, `fistp`)
- Retorno en `eax`

---

## Ejecución

### 1. Crear entorno virtual

python3 -m venv venv
source venv/bin/activate

### 2. Compilar
nasm -f elf32 calc.asm -o calc.o
gcc -m32 -shared -o libcalculator.so -fPIC calculator.c calc.o

### 3. Ejecutar
python api_connection.py


---

### Resultado

Se obtiene el índice GINI de Argentina, se procesa en Assembly y se visualiza en un gráfico.

---

### Conclusión

El trabajo demuestra la integración entre distintos niveles:

- Alto nivel: Python  
- Medio nivel: C  
- Bajo nivel: Assembly  

Además, se implementa el uso del stack y la FPU correctamente.

