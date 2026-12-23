import sys
import time
import threading


# finding name of opponent
opponent_name = input("Enter the name of the opponent team: ")

# setting and starting the timer
match_finished = threading.Event()

try:
    length = int(input("How long should the match be? Type in seconds."))
except ValueError:
    print("Please type an integer")
else:
    print("Timer set!")


# starting the match
match1 = input("Say 'Start' to begin the match: ")
if match1.lower() == "start":
    print("The Match has started!")
    # function for the timer

    def timer():
        time.sleep(length)
        match_finished.set()

    timer_thread = threading.Thread(target=timer)
    timer_thread.start()

else:
    print("Start time was never created.")
    sys.exit()


# functions

home_team = {
    "name": "Guildford",
    "goals": 0,
    "saves": 0
}

opponent_team = {
    "name": opponent_name,
    "goals": 0,
    "saves": 0
}


# saves


def add_save(current_saves):
    current_saves = current_saves + 1
    return current_saves


# goals
def add_goal(current_goal):
    current_goal = current_goal + 1
    return current_goal


saves = 0
# placing save data
# while the thread has not been completel, the 'while not match_finished.is_set():' would be in place
while not match_finished.is_set():

    # placing the saves
    save_action = input("Enter 'save' to record a save: ")
    if save_action == "save":
        team = input(
            f"What team made the save?: Home team or {opponent_team['name']}: ")
        if team.lower() == "home team":
            home_team["saves"] = add_save(home_team["saves"])
            print(f"{home_team['name']} saves: {home_team['saves']} ")

        elif team.lower() == opponent_team["name"].lower():
            opponent_team["saves"] = add_save(opponent_team["saves"])
            print(f"{opponent_team['name']} saves: {opponent_team['saves']} ")

    # placing the goals
    goal_action = input("Enter 'goal' to record a goal: ")
    if goal_action == "goal":
        team = input(
            f"What team made the goal?: Home team or {opponent_team['name']}: ")
        if team.lower() == "home team":
            home_team["goals"] = add_goal(home_team["goals"])
            print(f"{home_team['name']} goals: {home_team['goals']} ")

        elif team.lower() == opponent_team["name"].lower():
            opponent_team["goals"] = add_goal(opponent_team["goals"])
            print(f"{opponent_team['name']} goals: {opponent_team['goals']} ")

print("Time is up! Match has ended.")