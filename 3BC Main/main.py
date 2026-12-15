""" Dec 14, 2026 -- THIRD-BASE COACH SIMULATOR. A project to train 3B-C decision making in high school baseball, using PyGame.
"""

# --- Variables ---
batted_ball_s = 1.0
fielding_s = 0.75
throw_s = 1.2

runner_ftps = 19.6
base_ft = 90


# --- Functions ---

def out_or_safe(run_to_1B_s, defensive_s):
    if defensive_s < run_to_1B_s:
        return "Out!"
    return "Safe!"

# --- Game play ---
# Make python main.py print the grounder event by event
# Report each event's play-clock time, and end with the call.
# Write the output you expect by hand before you run it.

"""
**Inventory of events**
- Defensive stream:
    Contact to fielding
    Fielding to throw
    Throw to catch
- Offensive stream
    Contact = start running
    Run to 1B

**Dict and printing the play**
Add each var as a key to the dict as we go
1. Contact: s = 0.00
2. Able to put out runner: s_defensive = sum of end to end defensive stream (c-f, f-t, t-c)
3. Use runner_ft to calculate runner's distance covered at s_defensive 
4. Send to out_or_safe(). Get result. Also store in dict.
5. Sort dict.
6. Use a loop to report the end to end play.
"""

play_dict = {"Contact Clock Seconds": 0.0}

play_dict["Batted Ball Clock Seconds"] = play_dict["Contact Clock Seconds"] + batted_ball_s
play_dict["Fielding Clock Seconds"] = play_dict["Batted Ball Clock Seconds"] + fielding_s
play_dict["Force Out 1B Clock Seconds"] = play_dict["Fielding Clock Seconds"] + throw_s

## Get the clock time at which R0 touches 1B
play_dict["Runner 1B Clock Seconds"] = base_ft / runner_ftps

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




# region
def end_to_end_play(home_to_1b_ft, runner_ftps, batted_ball_s, fielding_s, throw_s):
    run_to_1B_s = home_to_1b_ft / runner_ftps
    defensive_s = defensive_play_s(batted_ball_s, fielding_s, throw_s)
    
    return out_or_safe(run_to_1B_s, defensive_s)

def runner_ft(contact_s, runner_ftps):
    return contact_s * runner_ftps


def defensive_play_s(batted_ball_s, fielding_s, throw_s):
    return batted_ball_s + fielding_s + throw_s

# endregion

if __name__ == "__main__":
    pass
