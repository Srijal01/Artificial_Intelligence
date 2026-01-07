def get_yes_no(question): 
    while True: 
        response = input(question + " (yes/no): ").lower().strip() 
        if response in ['yes', 'no']: 
            return response == 'yes' 
        print("Please answer with 'yes' or 'no'.") 
def home_energy_advisor(): 
    print("� Welcome to the Home Energy Advisor Expert System\n") 
    ac_all_day = get_yes_no("Do you run the air conditioner all day?") 
    windows_open = get_yes_no("Do you often keep windows open while AC is on?") 
    lights_on = get_yes_no("Do you leave lights on in unused rooms?") 
    old_appliances = get_yes_no("Are your appliances more than 10 years old?") 
    high_bill = get_yes_no("Is your electricity bill very high?") 
    day_usage = get_yes_no("Do you use major appliances mostly during the daytime?") 
    print("\n� Energy Saving Suggestions:") 
    if ac_all_day and windows_open: 
        print("- Close windows when AC is on to save energy.") 
    if lights_on: 
        print("- Turn off unused lights or install motion sensors.") 
    if old_appliances: 
        print("- Consider upgrading to energy-efficient appliances.") 
    if high_bill and day_usage: 
        print("- Try using major appliances during off-peak hours (like late evening).") 
    if not (ac_all_day or lights_on or old_appliances or high_bill): 
        print("- Your current habits seem energy efficient!") 
    print("\n� Thank you for using the Home Energy Advisor!") 
# Run the system 
home_energy_advisor()