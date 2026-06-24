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

### Version 2.0
def calculate_insurance_cost(name, age, sex, bmi, num_of_children, smoker):
    estimated_cost = 250 * age - 128 * sex + 370 * bmi + 425 * num_of_children + 24000 * smoker - 12500
    print("The estimated insurance cost for " + name + " is " + str(estimated_cost) + " dollars.")
    return estimated_cost

# Invocación modular de perfiles
maria_insurance_cost = calculate_insurance_cost(name='Maria', age=28, sex=0, bmi=26.2, num_of_children=3, smoker=0)
omar_insurance_cost = calculate_insurance_cost(name='Omar', age=35, sex=1, bmi=22.2, num_of_children=0, smoker=1)
sky_insurance_cost = calculate_insurance_cost(name='Cielo', age=20, sex=0, bmi=23.9, num_of_children=0, smoker=0)

### Version 3.0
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
