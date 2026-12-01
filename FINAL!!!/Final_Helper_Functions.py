# -*- coding: utf-8 -*-
"""
Created on Sat Nov 28 11:06:11 2026

@author: gstre
"""
import pandas as pd
#%%
def Stress(Area_mm2, Force_N): return Force_N/Area_mm2
def Factor_Of_Safety(Yield_Strength,Stress): return Yield_Strength/Stress
def Ranking_Metric(FoS,Mass_Kg): return FoS / Mass_Kg
#%%
def Proper_Greetings(Min_FoS, Max_Mass, Max_Cost):
    FoS=input(f"Please enter a double for Minimum FoS (Default is: {Min_FoS}): ")
    Mass=input(f"Please enter a double for Max Mass (Default is: {Max_Mass} kg): ")
    Cost=input(f"Please enter an integer for Max Cost (Default is: {Max_Cost}): ")
    try:
        if(float(FoS) < Min_FoS):
            FoS = Min_FoS
    except:
        print(f"You entered an invalid number:{FoS} It will be {Min_FoS} to allow for it run.")
        FoS = Min_FoS
    try:
        if(float(Mass) < 0):
            Mass = Max_Mass
    except:
        print(f"You entered an invalid number:{Mass} It will be {Max_Mass} in order to allow for it run.")
        Mass = Max_Mass
    try:
        if(float(Cost) < 0):
            Cost = Max_Cost
    except:
        print(f"You entered an invalid number:{Cost} It will be {Max_Cost} in order to allow for it run.")
        Cost = Max_Cost
   
    return FoS, Cost, Mass
def Cleaning_Values(Input,Mass_Kg,Max_Cost):
    try:
        Input.dropna()
        Input.drop_duplicates(subset=['Design'], keep='first')
        Input = Input.query('Force_N > 0')
        Input = Input.query(f'Mass_kg <= {Mass_Kg} and Cost_USD < {Max_Cost}')
        return Input
    except:
        return