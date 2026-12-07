# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:59:05 2026

@author: gstre
"""
import pandas as pd
#%% Short Boyos
def Stress(Area_mm2, Force_N): return Force_N/Area_mm2
def Factor_Of_Safety(Yield_Strength,Stress): return Yield_Strength/Stress
def Ranking_Metric(FoS,Mass_Kg): return FoS / Mass_Kg
#%% Helpful Boyos
def Proper_Greetings(Min_FoS,Mass_Kg,Max_Cost):
    if (input("Do You want to input the base variables?(y/n): ") == "y"):
        FoS = input("Input a double for the required Factor of Safety (FoS) only:")
        Mass = input("Input a double for the Mass requirement (Mass_kg) only:")
        Cost = input("Input a double or integer for the Maximum Cost (Max_Cost) only:")
        if (FoS != float or FoS == None):
            FoS = Min_FoS
            print("The FoS was not entered correctly. Defaulting to 2.0")
        if (Cost != float or Cost != int or Cost == None):
            Cost = Max_Cost
            print("The Cost was not entered correctly. Defaulting to 60")
        if (Mass != float or Mass == None):
            Mass = Mass_Kg
            print("The Mass was not entered correctly. Defaulting to 4.0")
    else: FoS = Min_FoS, Cost = Max_Cost, Mass = Mass_Kg
    return FoS,Mass,Cost
def Cleaning_Values(Input):
    try:
        Input.dropna()
        Input = Input.drop_duplicates()
        Input = Input.query('Force_N > 0')
        Input = Input.query('Area_mm2 > 0')
        Input = Input.query('Yield_MPa > 0')
        Input = Input.query('Cost_USD > 0')
        Input = Input.query('Mass_kg > 0')
        return Input
    except:
        print("SOMEONE FUCKED UP!")
        return 
def Culling_Infeasible_Candidates(Input,i_Mass,i_Cost,i_FoS):
    Input = Input.query(f'FoS >= {i_FoS}')
    Input = Input.query(f'Mass_kg <= {i_Mass}')
    Input = Input.query(f'Cost_USD <= {i_Cost}')
    return Input
#%% THE FUNNY BOI
class Bread:
    def __init__(self):
        self.Bread_Type = input("What is Your Favorite type of bread?: ")
        if (self.Bread_Type == 'None'):
            return
        self.Loaf_Count = int(input("How many Loafs do You need?: "))
    def time(self):
        if(self.Bread_Type != 'None'):
            if (self.Bread_Type == "Italian bread" or self.Bread_Type == "Italian"):
                name = input("What is your first name?: ")
                if(name == "Rodrigo"):
                        print("This line of code is expecting no one else called Rodrigo likes Italian bread. \nHello Professor! I enjoyed your class and hope you are well. Enjoy the bread! I do feel that AI is something You should advertise less, and ensure that people who are using it to code are understanding what is actually happening. The stance that it's a tool means You know how to use it, and You should check they are using it right. Anyways thank you for being my proffessor during this semseter.")
            Bread_csv = pd.read_csv('Resources/Bread_image.csv')
            print(Bread_csv.to_string(index=False))
            while(self.Loaf_Count != 0):
                self.Loaf_Count = self.Loaf_Count-1
                print(self.Bread_Type)