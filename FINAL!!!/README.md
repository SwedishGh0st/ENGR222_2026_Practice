# ENGR222_2026_Practice
This is a repository for my Engr222 class final, and this should be read before running this code.
## Files

ENGR222_Bracket_Project/
|-- README.md #This is designed to explain what each thing provides toward this projects functionality
|-- Final_Helper_Functions.py #This is designed to hold all the functions that I use, and make the main file smaller
|-- final_file_utils.py #This is designed to help with loading CSV files and saveing CSV files through the file directory.
|-- Gavin_S.W._ENGR222_Final.py #This is designed to be the main file, and is the one that should be run to get the desired outcome.
|-- Resources/
| |-- bracket_designs.csv #This is designed to be the input file.
| \-- Bread_image.csv #This is designed to make putting an image of bread on the console easier.
|-- results/
| |-- analyzed_designs.csv #This is designed to be where the designs that were legitimate values are stored.
| |-- feasible_designs.csv #This is designed to hold the ones that pass the requirements and is stored from highest to lowest.
| \-- Summary.txt #This is designed to explain why the highest was so high, and to say what was the highest.
\-- figures/
 |-- mass_vs_fos.png #This is designed to be an image file showing the correlation of Mass to Factor of safety.
 \-- feasible_safety_per_kg.png #This is designed to an image of the top scorers, and the designs that were the best.
 
# Author:
Gavin Wesley Streets Wood
#Bracket Design Analysis and Selection

## Introduction
You can read the program file name, but it is the Bracket project calculator.
This program is not desgined to replace critical judgement of people, and still should be double checked on occasions.
This program was designed to intake a CSV containing the following infromation in order;
    Designs name peferably as a string, Material Composition also peferably a string, Area_mm2 of a bracket as a integer, The Mass in kg that design wieghs as a float, 
    Force applied in Newtons as an integer, Yield point in MPa as an integer, and lastly the Maximum Cost_USD as an integer with no special characters.
## Project overview
Inputs;
bracket_designs.csv
    This is designed for aspecific style of inputs.
Minimum Factor Of Safety
    This is a defining a bracket requirement, and it will default to the value 2.0 FoS.
Maximum Cost
    This is a defining a bracket requirement, and it will default to the value 4.0 kg.
Maximum Mass
    This is a defining a bracket requirement, and it will default to the value 4.0 kg. 
Bread Type
    This is a string that can be anything really, but if You wish to skip this part of the program enter "None" to not deal with this.
Bread Amount
    This is just an integer asking how many times You want the bread type printed on the console. If Bread type is typed as "None" this is irrelevant.

Outputs;
analyzed_designs.csv is a CSV of all the data actually measured.
feasible_designs.csv is the ranking of the feasible designs based on the requirements
summary.txt is a text file of what scored the best and why
mass_vs_foS.png a pltted graph the mass to the fos of each desgin
feasible_safety_per_kg.png an plotted graph of the best scorers ranked best to worst

Requirements;
pathlib
matplotlib
pandas

## Calculations used
Stress MPa is Force_N / Area in mm^2
FoS  is Stress MPa / Yield MPa
Ranking Metric is the Factor of Safety / Mass in kg
## Methods
[Data cleaning + calculations + rankning]
explain the main computational steps, equations, validation/cleaning rules, libraries used, and how the
analysis is organized.
## How to Run
1. This repository only really needs the following changed to fit the circumstances;
    1a. The bracket_design.CSV needs to be updated to match the situation
    1b. The bracket requirements if they need to be updated.
2. The python file Gavin_S.W._ENGR222_Final.py must be run, and the command prompts must be responded to.
3. The outputs are in the results file.
give step-by-step instructions so another person can download/clone the repository and run the
analysis from start to finish.