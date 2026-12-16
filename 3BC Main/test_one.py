""" Pytest tests. Dec 14, 2026 """

from main import runner_ft
from main import defensive_play_s
from main import out_or_safe
from main import end_to_end_play
from main import play_maker
from main import Player


# --- Test F ---

batted_ball_s = 1.25
fielding_s = 1.25
throw_s = 1.5

runner_ftps = 22.5
base_ft = 90

player_a = Player("A", None, batted_ball_s, fielding_s, throw_s)
player_j = Player("J", runner_ftps, None, None, None)

players_dict = {"A": player_a, "J": player_j}

def test_f3():
    play_dict = play_maker(players_dict, base_ft)
    play_r0_outcome = out_or_safe( play_dict["Runner 1B Clock Seconds"], play_dict["Force Out 1B Clock Seconds"] )
    
    assert play_r0_outcome == "Safe!"
    assert play_dict["Batted Ball Clock Seconds"] == 1.25
    assert play_dict["Fielding Clock Seconds"] == 2.5
    assert play_dict["Force Out 1B Clock Seconds"] == 4.0
    assert play_dict["Runner 1B Clock Seconds"] == 4.0



"""
# --- Test A ---
contact_s_test_a = 2.5
runner_ftps_test_a = 19.6

def test_a():
    x = runner_ft(contact_s_test_a, runner_ftps_test_a)
    assert round(x, 1) == 49.0 


# --- Test B ---
batted_ball_s_test_b = 1.0
fielding_s_test_b = 0.75
throw_s_test_b = 1.2

def test_b():
    x = defensive_play_s(batted_ball_s_test_b, fielding_s_test_b, throw_s_test_b)
    assert x == 2.95  

# --- Test C ---
run_to_1B_s_test_c = 5
defensive_s_test_c = 4

def test_c():
    x = out_or_safe(run_to_1B_s_test_c, defensive_s_test_c)
    assert x ==  "Out!" 
    
# --- Test D ---
run_s_test_d = 4
defensive_s_test_d = 4

def test_d():
    x = out_or_safe(run_s_test_d, defensive_s_test_d)
    assert x == "Safe!" 

# --- Test E ---
home_to_1b_ft = 90
runner_ftps_test_e = 19.6
batted_ball_s_test_e = 1.0
fielding_s_test_e = 0.75
throw_s_test_e = 1.2

def test_e():
    x = end_to_end_play(home_to_1b_ft, runner_ftps_test_e, batted_ball_s_test_e, fielding_s_test_e, throw_s_test_e)
    assert x == "Out!"


"""