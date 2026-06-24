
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
