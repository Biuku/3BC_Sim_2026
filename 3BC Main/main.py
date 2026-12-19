""" Dec 19, 2026 -- THIRD-BASE COACH SIMULATOR. A project to train 3B-C decision making in high school baseball, using PyGame.
Rung 2
"""

from settings import core_settings

from collections import namedtuple
import sys

# --- Variables ---
batted_ball_s = 1.25
fielding_s = 1.25
throw_s = 1.0

runner_ftps = 22.5
base_ft = 90

coord_home = core_settings.coord_home
coord_two_b = core_settings.coord_two_b
coord_one_b = core_settings.coord_one_b
coord_three_b = core_settings.coord_three_b


Player = namedtuple("Player", ["name", "runner_ftps", "batted_ball_s", "fielding_s", "throw_s"])

player_a = Player("A", None, 1.25, 1.25, 1.0)
player_j = Player("J", 22.5, None, None, None)

players_dict = {"A": player_a, "J": player_j}


# --- Functions ---

def out_or_safe(run_to_1b_s, defensive_s):
    if defensive_s < run_to_1b_s:
        return "Out!"
    return "Safe!"

# An exact tie, through main.py. Pick the numbers so the runner and the ball reach first at the same moment.
# Write the printout you expect by hand first. Then run it.


def play_maker(players_dict, base_ft):
    play_dict = {"Contact Clock Seconds": 0.0}
    play_dict["Batted Ball Clock Seconds"] = play_dict["Contact Clock Seconds"] + players_dict["A"].batted_ball_s
    play_dict["Fielding Clock Seconds"] = play_dict["Batted Ball Clock Seconds"] + players_dict["A"].fielding_s
    play_dict["Force Out 1B Clock Seconds"] = play_dict["Fielding Clock Seconds"] + players_dict["A"].throw_s
    play_dict["Runner 1B Clock Seconds"] = base_ft / players_dict["J"].runner_ftps
    return play_dict
   
play_dict = play_maker(players_dict, base_ft)

## Determine whether the runner is out
play_r0_outcome = out_or_safe( play_dict["Runner 1B Clock Seconds"], play_dict["Force Out 1B Clock Seconds"] )

## Sort the dict
sorted_play_dict = dict( sorted(play_dict.items(), key=lambda item: item[1] ))


print("\n\n")

i = 1
for k, v in sorted_play_dict.items():
    print(f"{i}. {k}: {round(v, 2)} second mark")
    i+=1

print(f"\nOutcome: Runner is {play_r0_outcome}\n\n")

### TEST -- PRINT BASE COORD ###
print("\n")
print(f"Home: {coord_home}")
print(f"1B: {coord_one_b}")
print(f"2B: {coord_two_b}")
print(f"3B: {coord_three_b}")
print("\n\n")


# region
def end_to_end_play(home_to_1b_ft, runner_ftps, batted_ball_s, fielding_s, throw_s):
    run_to_1b_s = home_to_1b_ft / runner_ftps
    defensive_s = defensive_play_s(batted_ball_s, fielding_s, throw_s)
    
    return out_or_safe(run_to_1b_s, defensive_s)

def runner_ft(contact_s, runner_ftps):
    return contact_s * runner_ftps


def defensive_play_s(batted_ball_s, fielding_s, throw_s):
    return batted_ball_s + fielding_s + throw_s

# endregion

if __name__ == "__main__":
    pass