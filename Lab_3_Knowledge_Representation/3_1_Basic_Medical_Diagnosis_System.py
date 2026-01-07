#Write programs for illustrating the concepts knowledge representation systems rule based (program with if then rules). 
#---This example simulates a basic medical diagnosis system to identify common illnesses based on user input.--- 
def diagnose(symptoms): 
    # Rule-based knowledge system using if-then rules 
    if 'fever' in symptoms and 'cough' in symptoms and 'sore throat' in symptoms: 
        return "You may have the flu." 
    elif 'fever' in symptoms and 'rash' in symptoms: 
        return "You may have measles." 
    elif 'headache' in symptoms and 'nausea' in symptoms: 
        return "You may be experiencing a migraine." 
    elif 'sneezing' in symptoms and 'runny nose' in symptoms: 
        return "You may have the common cold." 
    elif 'chest pain' in symptoms and 'shortness of breath' in symptoms: 
        return "You may have a heart condition. Please consult a doctor immediately." 
    else: 
        return "Diagnosis unclear. More symptoms or tests are needed." 
 
# Input from user 
print("Welcome to the basic medical diagnosis system.") 
print("Enter your symptoms separated by commas (e.g., fever,cough):") 
user_input = input("Symptoms: ") 
 
# Process input 
symptoms = [sym.strip().lower() for sym in user_input.split(',')] 
 
# Diagnosis 
result = diagnose(symptoms) 
print("\nDiagnosis result:") 
print(result) 