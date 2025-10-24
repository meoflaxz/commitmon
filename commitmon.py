# commitmon.py - your personal habit tracker
# build habits, grow your commitment monster!

def show_monster(completed_count, total_count):

    percentage = (completed_count / total_count ) * 100

    print("="*40)

    print(f"{completed_count} / {total_count} complete")

    MONSTERS = {
                "egg": {"name": "Egg", "emoji": "🥚", "min": 0, "max": 0},
                "baby": {"name": "Baby", "emoji": "🐣", "min": 1, "max": 33.9},
                "rookie": {"name": "Rookie", "emoji": "🦎", "min": 34, "max": 66.9},
                "champion": {"name": "Champion", "emoji": "🦖", "min": 67, "max": 99.9},
                "mega": {"name": "Mega", "emoji": "👹", "min": 100, "max": 100}
    }
    current_stage = None

    for key, data in MONSTERS.items():
        if data["min"] <= percentage <= data["max"]:
            current_stage = data
            break

    if current_stage:
        print(f"Your digimon is {current_stage['name']}, {current_stage['emoji']}")

    # if percentage == 0:
    #     stage
    #     print("Just a fucking baby")
    # elif percentage < 50:


    print("="*40)
                 
def main():
    habits = [
        "Exercise",
        "Read",
        "Sleep"
    ]

    for i, habit in enumerate(habits, 1):
        print(f"{i}. [] {habit}")
    print()
  

    user_input = input("Which habits you complete? Enter number like 1,2,3:")
    characters = user_input.split(',')

    full_habits = []

    for char in characters:
        if char.strip().isdigit():
            number = int(char)

            if 1 <= number <= len(habits):
                habit_name = habits[number - 1]
                full_habits.append(habit_name)
                print(f"You entered {number}")
    
    if full_habits:
        for habit in full_habits:
            print(f" [X] {habit}")
    else:
        print("None yet. fucking noob")

    print(f"Score {len(full_habits)}/{len(habits)}")
    show_monster(len(full_habits), len(habits))

if __name__ == "__main__":
    main()