""" Dec 19, 2026 -- THIRD-BASE COACH SIMULATOR. A project to train 3B-C decision making in high school baseball, using PyGame.
Rung 2
"""

import math as m

# ============================================================
# DEFINE VARIABLES 
# ============================================================

base_length_ft = 90

# ============================================================
# Base Coord
# ============================================================

# --- Home ---
coord_home = (0,0)

# --- 2B ---
two_b_x = 0
two_b_y = m.sqrt(base_length_ft**2 + base_length_ft**2)

coord_two_b = (two_b_x, two_b_y)

# --- 1B ---
hyp = base_length_ft
theta_deg = 45

one_b_x = adj = hyp * m.cos(m.radians(theta_deg))
one_b_y = opp = hyp * m.sin(m.radians(theta_deg))

coord_one_b = (one_b_x, one_b_y)

# --- 3B ---
three_b_x = -one_b_x
three_b_y = one_b_y

coord_three_b = (three_b_x, one_b_y)