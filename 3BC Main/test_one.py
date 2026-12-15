""" Pytest tests. Dec 14, 2026 """

from main import runner_ft
from main import defensive_play_s
from main import out_or_safe
from main import end_to_end_play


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