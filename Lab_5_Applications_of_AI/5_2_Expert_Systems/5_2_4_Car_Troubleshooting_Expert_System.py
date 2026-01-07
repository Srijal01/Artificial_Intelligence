def get_yes_no(question): 
    while True: 
        answer = input(question + " (yes/no): ").lower().strip() 
        if answer in ['yes', 'no']: 
            return answer == 'yes' 
        print("Please answer with 'yes' or 'no'.") 
def car_troubleshooter(): 
    print("� Car Troubleshooting Expert System\n") 
    engine_crank = get_yes_no("Does the engine crank when you turn the key?") 
    dashboard_lights = get_yes_no("Do the dashboard lights come on?") 
    clicking_sound = get_yes_no("Do you hear a clicking sound when starting?") 
    starts_then_dies = get_yes_no("Does the engine start and then die shortly after?") 
    dim_lights_while_driving = get_yes_no("Do your lights dim while driving?") 
    print("\n� Possible Diagnosis:") 
    if not engine_crank and not dashboard_lights: 
        print("- The battery might be dead or not connected.") 
    elif not engine_crank and dashboard_lights and clicking_sound: 
        print("- You may have a faulty starter motor.") 
    elif engine_crank and not starts_then_dies: 
        print("- The engine cranks but doesn't start: possible fuel system issue.") 
    elif starts_then_dies: 
        print("- Possible alternator problem or fuel delivery issue.") 
    elif dim_lights_while_driving: 
        print("- Alternator might not be charging the battery properly.") 
    else: 
        print("- Your issue doesn't match known rules. Consider visiting a mechanic.") 
    print("\n� Diagnosis complete. Drive safe!") 
# Run the system 
car_troubleshooter()