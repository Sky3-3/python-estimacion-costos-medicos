# Proyecto Python: Análisis y Estimación Lineal de Costos de Seguro Médico

Este repositorio contiene un proyecto práctico desarrollado en Python enfocado en la manipulación de variables, operadores aritméticos compuestos y formateo de cadenas de texto. El objetivo del script es modelar una fórmula matemática multivariable que estima el costo anual del seguro médico de un individuo y evaluar de manera aislada cómo afectan diferentes factores demográficos y de salud al precio final.

---

## Código Python del Proyecto

El script define un perfil inicial, calcula su costo base y posteriormente aplica modificaciones incrementales a variables específicas para medir variaciones financieras exactas:

```python
# Definición de variables demográficas y de salud iniciales
age = 28
sex = 0  # 0 representa femenino, 1 representa masculino
bmi = 26.2
num_of_children = 3
smoker = 0  # 0 representa no fumador, 1 representa fumador

# Aplicación de la fórmula matemática para el costo base
insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500

print("This person's insurance cost is " + str(insurance_cost) + " dollars.")

# Evaluación del Factor Edad
age += 4
new_insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
change_in_insurance_cost = new_insurance_cost - insurance_cost
print("The change in cost of insurance after increasing the age by 4 years is " + str(change_in_insurance_cost) + " dollars.")

# Evaluación del Factor IMC (Índice de Masa Corporal)
age -= 4  # Reestablecer variable edad
bmi += 3.1
new_insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
change_in_insurance_cost = new_insurance_cost - insurance_cost
print("The change in estimated insurance cost after increasing BMI by 3.1 is " + str(change_in_insurance_cost) + " dollars.")

# Evaluación del Factor Género (Masculino vs Femenino)
bmi -= 3.1  # Reestablecer variable IMC
sex = 1
new_insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
change_in_insurance_cost = new_insurance_cost - insurance_cost
print("The change in estimated cost for being male instead of female is " + str(change_in_insurance_cost) + " dollars.")

# Práctica Adicional: Combinación de factores (Reducción de hijos y estado de fumador activo)
smoker = 1
num_of_children = 2
new_insurance_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
change_in_insurance_cost = new_insurance_cost - insurance_cost
print("El costo estimado por tener hijos y ser fumador es " + str(change_in_insurance_cost) + " dolares.")

```

---

## Simulación del Impacto de Variables

Para visualizar el comportamiento de la lógica algorítmica del script, se detalla el valor asignado a cada parámetro durante las fases de ejecución y el impacto económico calculado en la salida de consola.

### 1. Variables de Control de Entrada

| Escenario | Edad (age) | Sexo (sex) | IMC (bmi) | Hijos (num_of_children) | Fumador (smoker) |
| --- | --- | --- | --- | --- | --- |
| Perfil Inicial Base | 28 | 0 | 26.2 | 3 | 0 |
| Fase 1: Incremento Edad | 32 | 0 | 26.2 | 3 | 0 |
| Fase 2: Incremento IMC | 28 | 0 | 29.3 | 3 | 0 |
| Fase 3: Cambio de Género | 28 | 1 | 26.2 | 3 | 0 |
| Práctica: Variables Mixtas | 28 | 1 | 26.2 | 2 | 1 |

### 2. Resultados del Análisis en Consola

Cuando el intérprete ejecuta las operaciones matemáticas, procesa las diferencias relativas generando las siguientes salidas formales:

| Métrica Evaluada | Valor de Salida Calculado | Significado Económico |
| --- | --- | --- |
| Costo Base Inicial | 5469.0 dólares | Gasto anual estimado del perfil base. |
| Variación por Edad (+4 años) | 1000.0 dólares | Incremento penalizado por envejecimiento. |
| Variación por IMC (+3.1) | 1147.0 dólares | Incremento de costo por riesgo de masa corporal. |
| Variación por Género (Masculino) | -128.0 dólares | Reducción según los coeficientes del modelo lineal. |
| Variación Combinada Final | 23447.0 dólares | Costo total ajustado al perfil de riesgo activo. |

---

## Origen de los Datos

Los parámetros de ponderación y el contexto analítico de este desarrollo están basados en las dimensiones de estudio del conjunto de datos médicos disponible en la plataforma de Ciencia de Datos de Kaggle: [Medical Insurance Dataset](https://www.kaggle.com/datasets/mirichoi0218/insurance).
