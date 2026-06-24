# Proyecto Python: Análisis y Estimación de Costos de Seguro Médico

Este repositorio documenta el desarrollo y la evolución lógica de un script en Python diseñado para evaluar el impacto de variables demográficas y de salud sobre los costos de coberturas médicas. El proyecto está estructurado cronológicamente en versiones para reflejar el progreso del diseño de software.

---

## 📅 Historial de Versiones y Evolución del Código

### 🔹 Versión 1.0: Enfoque Secuencial Básico
En esta primera etapa se establecieron las variables de control iniciales y se aplicó una fórmula polinomial de forma directa y secuencial para medir las variaciones individuales alterando los valores en memoria paso a paso.

#### Código Fuente - V1.0
```python
age = 28
sex = 0
bmi = 26.2
num_of_children = 3
smoker = 0

insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
print("This person's insurance cost is " + str(insurance_cost) + " dollars.")

# Factor Edad
age += 4
new_insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
change_in_insurance_cost = new_insurance_cost - insurance_cost
print("The change in cost after increasing age by 4 years is " + str(change_in_insurance_cost) + " dollars.")

```

#### Simulación de Impacto Estadístico (V1.0)

| Variable Modificada | Valor Evaluado | Impacto Económico Directo |
| --- | --- | --- |
| Perfil Base Inicial | Edad: 28 | 5469.0 dólares (Costo Base) |
| Incremento de Edad | Edad: 32 (+4) | +1000.0 dólares de variación |

---

### 🔹 Versión 2.0: Transición a Funciones Modulares (Modularización)

Para optimizar el código, evitar la duplicación de bloques aritméticos (Principio DRY) y permitir la evaluación de múltiples perfiles en paralelo, la lógica secuencial fue encapsulada dentro de funciones parametrizadas (`def`) con retorno de datos (`return`).

#### Código Fuente - V2.0

```python
def calculate_insurance_cost(name, age, sex, bmi, num_of_children, smoker):
    estimated_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
    print("The estimated insurance cost for " + name + " is " + str(estimated_cost) + " dollars.")
    return estimated_cost

# Invocación modular de perfiles
maria_insurance_cost = calculate_insurance_cost(name='Maria', age=28, sex=0, bmi=26.2, num_of_children=3, smoker=0)
omar_insurance_cost = calculate_insurance_cost(name='Omar', age=35, sex=1, bmi=22.2, num_of_children=0, smoker=1)
sky_insurance_cost = calculate_insurance_cost(name='Cielo', age=20, sex=0, bmi=23.9, num_of_children=0, smoker=0)

```

---

### 🔹 Versión 3.0: Registro Histórico Continuo y Estructuras de Datos

La última actualización integra el concepto de continuidad temporal. El sistema simula una línea de tiempo donde cada perfil procesado por las funciones modulares se inserta de forma dinámica en una estructura de datos indexada (Lista) mediante el método `.append()`, permitiendo auditar un registro histórico persistente en memoria.

#### Código Fuente - V3.0 (Versión Actual del Repositorio)

```python
def calculate_insurance_cost(name, age, sex, bmi, num_of_children, smoker):
    estimated_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
    print("The estimated insurance cost for " + name + " is " + str(estimated_cost) + " dollars.")
    return estimated_cost

# Inicialización de la base de datos en memoria
insurance_data_records = []

# Registro continuo cronológico
cost_maria = calculate_insurance_cost(name='Maria', age=28, sex=0, bmi=26.2, num_of_children=3, smoker=0)
insurance_data_records.append(("Maria", cost_maria))

cost_omar = calculate_insurance_cost(name='Omar', age=35, sex=1, bmi=22.2, num_of_children=0, smoker=1)
insurance_data_records.append(("Omar", cost_omar))

cost_cielo = calculate_insurance_cost(name='Cielo', age=20, sex=0, bmi=23.9, num_of_children=0, smoker=0)
insurance_data_records.append(("Cielo", cost_cielo))

# Auditoría iterativa del historial guardado
print("\n--- Historial Completo de Registros Guardados ---")
for record in insurance_data_records:
    print("Paciente: " + record[0] + " | Costo Estimado: " + str(record[1]) + " dólares.")

# Función para análisis comparativo basado en índices del historial
def calculate_cost_difference(cost1, cost2):
    cost_difference = cost1 - cost2
    print("\nThe difference in insurance cost is " + str(cost_difference) + " dollars.")
    return cost_difference

calculate_cost_difference(insurance_data_records[2][1], insurance_data_records[1][1])

```

#### Estado de la Estructura Colectiva en Memoria

| Índice del Registro | Tupla Almacenada (Nombre, Valor) | Identificador | Costo Vinculado |
| --- | --- | --- | --- |
| `[0]` | `("Maria", 5469.0)` | Maria | 5469.0 dólares |
| `[1]` | `("Omar", 28336.0)` | Omar | 28336.0 dólares |
| `[2]` | `("Cielo", 1343.0)` | Cielo | 1343.0 dólares |

---

## 📝 Conceptos Técnicos Acumulados

* **Paradigma Secuencial**: Manipulación manual y lineal del estado de las variables.
* **Encapsulamiento y Modularidad (`def` / `return`)**: Reutilización de bloques lógicos bajo el principio DRY (Don't Repeat Yourself).
* **Estructuras de Datos (`Lists` / `.append()`)**: Gestión de colecciones mutables ordenadas para garantizar un almacenamiento indexado continuo.

---

## Origen de los Datos

El contexto de las variables analíticas empleadas para la parametrización de las funciones toma como referencia el set de datos médicos disponible en la plataforma de Kaggle: [Medical Insurance Dataset](https://www.kaggle.com/datasets/mirichoi0218/insurance).



Los parámetros de ponderación y el contexto analítico de este desarrollo están basados en las dimensiones de estudio del conjunto de datos médicos disponible en la plataforma de Ciencia de Datos de Kaggle: [Medical Insurance Dataset](https://www.kaggle.com/datasets/mirichoi0218/insurance).
