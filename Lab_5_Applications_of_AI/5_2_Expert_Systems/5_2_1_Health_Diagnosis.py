def get_yes_no(question): 
    while True: 
        response = input(question + " (yes/no): ").strip().lower() 
        if response in ['yes', 'no']: 
            return response == 'yes' 
        print("Please answer with 'yes' or 'no'.") 
def diagnose(): 
    print("� Simple Health Diagnosis Expert System") 
    fever = get_yes_no("Do you have a fever?") 
    cough = get_yes_no("Do you have a cough?") 
    sneezing = get_yes_no("Are you sneezing?") 
    body_ache = get_yes_no("Do you have body aches?") 
    itchy_eyes = get_yes_no("Do you have itchy or watery eyes?") 
    # Rule-based decision making 
    if fever and cough and body_ache: 
        diagnosis = "You may have the flu." 
    elif sneezing and itchy_eyes and not fever: 
        diagnosis = "You may have an allergy." 
    elif cough and sneezing and not fever: 
        diagnosis = "You may have a common cold." 
    else: 
        diagnosis = "Your symptoms are unclear. Please consult a doctor." 
    print("\n� Diagnosis Result: " + diagnosis) 
# Run the expert system 
diagnose() 