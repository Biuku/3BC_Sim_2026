"""
July 25, 2026 -- This project is an At-bat Simulator. 
  - A text-based, multiple choice "simulation" of complete at-bats designed to train hitters to think about what pitch to expect next.
  - E.g., You just took a fat FF for a strike and it's 1-2. Do you expect another, or a set-up pitch?
v0.2: Going to refactor v0.1. First time vibe-coding (a bit -- not copy-pasting, just reading). It's causing me to lose touch with how stuff works. 
"""
import random


class AtBat:
    def __init__(self):
        self.balls = 0
        self.strikes = 0
    
    def get_count(self):
        return self.balls, self.strikes
    
    def add_ball(self):
        self.balls += 1
        
    def add_strike(self):
        self.strikes += 1
        
    def is_BB(self):
        return self.balls >= 4
    
    def is_K(self):
        return self.strikes >= 3

# region Data Structures

PITCH_TYPES = {
    "FF": "Four-seam Fastball",
    "CB": "Curveball",
    "CH": "Changeup",
}

ZONE_LOCATIONS = ["middle-middle", "middle and inside", "middle and outside",
                   "low and middle", "high and middle"]

EDGE_LOCATIONS = ["high and inside", "high and outside",
                   "low and inside", "low and outside"]

PITCH_WEIGHTS = {
    "neutral":      {"FF": 60, "CH": 20, "CB": 20},
    "must_strike":  {"FF": 70, "CH": 15, "CB": 15},
    "putaway":      {"FF": 30, "CH": 35, "CB": 35},
}

ZONE_WEIGHTS = {
    "neutral":      {"zone": 70, "edge": 30},
    "must_strike":  {"zone": 85, "edge": 15},
    "putaway":      {"zone": 25, "edge": 75},    
}

# endregion #

def welcome():
    print("\n*** Welcome to At-Bat Simulator -- ABSim v0.04 ***")

    # print("\nHow to use ABSim:")
    # print("  1. You'll be shown a game situation (count, outs, etc.)")
    # print("  2. Think about what pitch YOU would expect")

    input("\nPress Enter...\n")


# region Key Functions

# def display_options(options):
#     letters = "ABC"
#     print("\n What pitch do you expect next?")
    
#     for letter, option in zip(letters, options):
#         print(f" {letter}. {option}")
    
#     print(" Q. Quit")

def display_options(actual_pitch):
    letters = list("ABC")
    actual_letter = ""
    print("\n What pitch do you expect next?")
    
    for letter, pitch in zip(letters, PITCH_TYPES.keys() ):
        print(f" {letter}. {pitch}")
        if pitch == actual_pitch:
            actual_letter = letter
    
    print(" Q. Quit")
    
    return actual_letter


def simulate_pitch_outcome(zone):
    if zone == "zone":
        strike_chance = 0.65
    else:
        strike_chance = 0.35

    if random.random() < strike_chance:
        return "strike"
    else:
        return "ball"  

def get_situation(balls, strikes):
    if strikes == 2:
        return "putaway"
    if balls == 3:
        return "must_strike"
    return "neutral"

## Receives the pitch types and their weights for a given situation. Uses the weights to randomly choose a pitch
def weighted_pick(weight_dict):
    arsenal = list( weight_dict.keys() )
    weights = list( weight_dict.values() )
    num_choices = 1
    
    choice = random.choices(arsenal, weights, k = num_choices )
    return choice[0]  # randon.choices returns a list. We only have 1 element, but need just its value, not it inside of a list

 
def choose_actual_pitch(balls, strikes):
    situation = get_situation(balls, strikes)
    pitch = weighted_pick(PITCH_WEIGHTS[situation])

    #zone = weighted_pick(ZONE_WEIGHTS[situation])   
    #location = random.choice(ZONE_LOCATIONS if zone == "zone" else EDGE_LOCATIONS) ## Should refactor this to be more readable...
    
    print(f"*** TRACER inside choose_actual_picth() --> pitch = {pitch}")
    
    return f"{pitch}"
    #return f"{pitch} {location}", zone

## Build decoy options for the multiple choices
def build_options(actual, n=3):
    all_locations = ZONE_LOCATIONS + EDGE_LOCATIONS
    options= {actual}
    
    while len(options) < n:
        pitch = random.choice(list( PITCH_TYPES.keys() ))
        location = random.choice(all_locations)
        options.add(f"{pitch} {location}")
    
    options = list(options)
    random.shuffle(options)
    
    return options


# endregion

def main():
    at_bat_instance = AtBat()
    welcome()
        
    while True:
        balls, strikes = at_bat_instance.get_count()
        
        print(f"\n** Count: {balls}-{strikes} **")
        
        actual, zone = choose_actual_pitch(balls, strikes)
        actual_pitch = choose_actual_pitch(balls, strikes)
        
        options = build_options(actual)
        display_options(options)

        #actual_letter = display_options(actual_pitch)

        choice = input("\nYour guess: ").strip().upper()
        
        if choice == "Q":
            print("\nThanks, bye.\n")
            break
        
        if choice not in ["A","B","C"]:
            print("\nTry again")
            continue
        
        idx = "ABC".index(choice)
        guess = options[idx]
        
        print(f"\nYou guessed:  {guess}")
        print(f"Actual pitch: {actual}")

        if guess == actual:
            print("Correct! Nice read... ", end ="")
            #score += 1
        else:
            print("Nope... ", end ="")
        
        ## Pitch outcome is currently random -- not tied to your guess
        outcome = simulate_pitch_outcome(zone)
        
        if outcome == "ball":
            at_bat_instance.add_ball()
            print("Ball!")
        else:
            at_bat_instance.add_strike()
            print("Strike!")
        
        #print(f"Score: {score} / {rounds}")
        
        ## Determine whether the AB is over
        
        if at_bat_instance.is_BB():
            print(f"\nWalk! Count ended at: {at_bat_instance.get_count()}.\n")
            at_bat_instance = AtBat()
        elif at_bat_instance.is_K():
            print(f"\nStrikeout! Count ended at: {at_bat_instance.get_count()}.\n")
            at_bat_instance = AtBat()

        ## If the AB is not over, let the user choose when to start the next pitch
        input("\nReady for the next pitch? Press Enter...")

main()    