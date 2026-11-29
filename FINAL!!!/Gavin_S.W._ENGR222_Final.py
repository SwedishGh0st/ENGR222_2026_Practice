# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 12:45:04 2026

@author: Gavin Wesley Streets Wood
Bread.
"""
#%% Imports:
import pandas as pd
import matplotlib as mp
from pathlib import Path as P
from final_file_utils import load_cases, save_results
from Final_Helper_Functions import Proper_Greetings, Stress, Factor_Of_Safety, Ranking_Metric,Cleaning_Values
#%% Requirements:
Min_FoS = 2.0
Mass_Kg = 4.0
Max_Cost = 60
# Min_FoS, Mass_Kg, Max_Cost = Proper_Greetings(Min_FoS,Mass_Kg,Max_Cost)
#%% dictionary
project_dir = P.cwd()
Inputs = load_cases(project_dir)
#%%Cleaning Up the inpts
Inputs = Cleaning_Values(Inputs,Mass_Kg,Max_Cost)