#Write programs for implementing simple intelligent agents. 
import random 
class IntelligentVacuumAgent: 
    def __init__(self, rooms, goal_room): 
        self.room_states = {room: "Unknown" for room in rooms} 
        self.location = rooms[0] 
        self.rooms = rooms 
        self.goal_room = goal_room 
        self.utilities = {room: 0 for room in rooms} 
        self.dirt_frequency = {room: 0 for room in rooms}  # For learning 
    def simple_reflex(self, status): 
        if status == "Dirty": 
            return "Clean" 
        return "Do nothing" 
    def model_based(self, location, status): 
        self.room_states[location] = status 
    def goal_based(self): 
        if self.location != self.goal_room: 
            loc_index = self.rooms.index(self.location) 
            goal_index = self.rooms.index(self.goal_room) 
            if loc_index < goal_index: 
                return "Move Right" 
            elif loc_index > goal_index: 
                return "Move Left" 
        return "At Goal" 
    def utility_based(self): 
        best_room = max(self.utilities, key=self.utilities.get) 
        return best_room 
    def learning_agent(self, room, status): 
        # Learn dirtiness frequency 
        if status == "Dirty": 
            self.dirt_frequency[room] += 1 
        # Boost utility if room is often dirty 
        self.utilities[room] += self.dirt_frequency[room] * 0.5 
    def update_utilities(self, room, action): 
        if action == "Clean": 
            self.utilities[room] += 5 
    def act(self, percept): 
        status = percept[self.location] 
        # Reflex: clean if dirty 
        action = self.simple_reflex(status) 
        print(f"[Reflex] Room {self.location} is {status} => Action: {action}") 
        # Model-Based: remember room state 
        self.model_based(self.location, status) 
        # Learning Agent: update learning from experience 
        self.learning_agent(self.location, status) 
        # Update utility based on action 
        self.update_utilities(self.location, action) 
        # Goal-Based: move toward target 
        goal_action = self.goal_based() 
        if goal_action == "Move Right": 
            current_index = self.rooms.index(self.location) 
            self.location = self.rooms[min(current_index + 1, len(self.rooms) - 1)] 
            print(f"[Goal] Moving Right to {self.location}") 
        elif goal_action == "Move Left": 
            current_index = self.rooms.index(self.location) 
            self.location = self.rooms[max(current_index - 1, 0)] 
            print(f"[Goal] Moving Left to {self.location}") 
        else: 
            print(f"[Goal] Reached goal at {self.location}") 
        # Utility-Based: suggest next best room 
        next_target = self.utility_based() 
        print(f"[Utility] Next best room (learned+clean): {next_target}") 
        print("-" * 50) 
# Simulate environment 
rooms = ['A', 'B', 'C'] 
goal_room = 'C' 
# Random environment generator (simulate changing world) 
def random_environment(): 
    return {room: random.choice(['Dirty', 'Clean']) for room in rooms} 
agent = IntelligentVacuumAgent(rooms, goal_room) 
# Run the agent for 6 steps in a dynamic world 
for i in range(6): 
    print(f"Step {i+1}") 
    percept = random_environment() 
    agent.act(percept)