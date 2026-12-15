"""
July 24, 2026 -- This project is an At-bat Simulator. 
  - A text-based, multiple choice "simulation" of complete at-bats designed to train hitters to think about what pitch to expect next.
  - E.g., You just took a fat FF for a strike and it's 1-2. Do you expect another, or a set-up pitch?
This version begins to add baseball IQ. Previous work in Jupyter just set a 'dumb' game loop. But this will require some more complex data structures, etc.
"""
import random


class AtBat:
    def __init__(self):
        self.balls = 0
        self.strikes = 0
    
    def count(self):
        return f"{self.balls}-{self.strikes}"
    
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

ZONE_LOCATIONS = ["down the middle", "middle and inside", "middle and outside",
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
    print("\nHow to use ABSim:")
    print("  1. You'll be shown a game situation (count, outs, etc.)")
    print("  2. Think about what pitch YOU would expect")
    input("\nPress Enter...\n")


# region Key Functions

def display_options(options):
    letters = "ABC"
    print("\n What pitch do you expect next?")
    
    for letter, option in zip(letters, options):
        print(f" {letter}. {option}")
    
    print(" Q.  Quit")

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

def weighted_pick(weight_dict):
    return random.choices(list(weight_dict.keys()), weights=list(weight_dict.values()), k=1)[0]

    """
    random.choices(
        list( weight_dict.keys() ), 
        weights=list(weight_dict.values()), 
        k=1
    )[0]
    """

## Choose Actual Pitch is the primary 'engine'
def choose_actual_pitch(balls, strikes):
    situation = get_situation(balls, strikes)
    pitch = weighted_pick(PITCH_WEIGHTS[situation])
    zone = weighted_pick(ZONE_WEIGHTS[situation])
    location = random.choice(ZONE_LOCATIONS if zone == "zone" else EDGE_LOCATIONS) ## Should refactor this to be more readable...
    
    x = f"{pitch} {location}"
    
    return f"{pitch} {location}", zone


def build_options(actual, n=3):
    all_locations = ZONE_LOCATIONS + EDGE_LOCATIONS
    options= {actual} ## I don't see any reason why this is a dict and not a list
     
    while len(options) < n:
        pitch = random.choice(list( PITCH_TYPES.keys() ))
        location = random.choice(all_locations)
        options.add(f"{pitch} {location}")
    
    options = list(options)
    random.shuffle(options)
   
    return options


# endregion

def main():
    welcome()
    score = 0
    rounds = 0
    at_bat = AtBat()
    
    while True:
        print(f"\n** Count: {at_bat.count()} **")
        actual, zone = choose_actual_pitch(at_bat.balls, at_bat.strikes)
        options = build_options(actual)
        display_options(options)
        choice = input("\nYour guess: ").strip().upper()
        
        if choice == "Q":
            print("\nThanks, bye.\n")
            break
        
        if choice not in ["A","B","C"]:
            print("\nTry again")
            continue
        
        idx = "ABC".index(choice)
        guess = options[idx]
        rounds += 1
        
        print(f"\nYou guessed:  {guess}")
        print(f"Actual pitch: {actual}")

        if guess == actual:
            print("\nCorrect! Nice read... ", end ="")
            score += 1
        else:
            print("\nNope... ", end ="")
        
        ## Pitch outcome is currently random -- not tied to your guess
        outcome = simulate_pitch_outcome(zone)
        
        if outcome == "ball":
            at_bat.add_ball()
            print("Ball!")
        else:
            at_bat.add_strike()
            print("Strike!")
        
        print(f"Score: {score} / {rounds}")
        
        ## Determine whether the AB is over
        
        if at_bat.is_BB():
            print(f"\nWalk! Count ended at: {at_bat.count()}.\n")
            at_bat = AtBat()
        elif at_bat.is_K():
            print(f"\nStrikeout! Count ended at: {at_bat.count()}.\n")
            at_bat = AtBat()

        ## If the AB is not over, let the user choose when to start the next pitch
        input("\nReady for the next pitch? Press Enter...")

main()    