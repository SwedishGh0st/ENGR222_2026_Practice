# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 12:45:04 2026

@author: Gavin Wesley Streets Wood
Bread.
"""
#%% Imports:
from pathlib import Path as P
import matplotlib.pyplot as plt
from final_file_utils import load_cases, save_results
from Final_Helper_Functions import Proper_Greetings, Stress, Factor_Of_Safety, Ranking_Metric,Cleaning_Values,Culling_Infeasible_Candidates,Bread
#%% Requirements:
Min_FoS = 2.0
Mass_Kg = 4.0
Max_Cost = 60
bread = Bread()
bread.time()
# Min_FoS, Mass_Kg, Max_Cost = Proper_Greetings(Min_FoS,Mass_Kg,Max_Cost)
#%% dictionary
project_dir = P.cwd()
Inputs = load_cases(project_dir, 'Resources\\bracket_designs_FINAL')
#%%Cleaning Up the inputs
Inputs['Stress_MPa'] = Inputs.apply(lambda row: Stress(row['Area_mm2'],row['Force_N']),axis=1)
Inputs['FoS'] = Inputs.apply(lambda row: Factor_Of_Safety(row['Yield_MPa'],row['Stress_MPa']),axis=1)
Cleaned = Cleaning_Values(Inputs)
save_results(Cleaned, project_dir,"analyzed_designs")
Cleaned = Culling_Infeasible_Candidates(Cleaned, Mass_Kg,Max_Cost, Min_FoS)
Cleaned['Rank'] = Cleaned.apply(lambda row: Ranking_Metric(row['FoS'],row['Mass_kg']),axis=1)
save_results(Cleaned, project_dir,"feasible_designs")
Cleaned = Cleaned.sort_values(by='Rank',ascending=False)
plt.figure(1)
plt.scatter(Inputs['Mass_kg'],Inputs["FoS"])
plt.title("FoS against Mass")
plt.xlabel("Mass in Kg")
plt.ylabel("Factor of Safety")
plt.axhline(Min_FoS)
plt.show()
plt.savefig("results/final_figure_1.png")
print(f"The following had the best Rank and was in the price range. Rank being determined by it's Factor of safety and Mass. Thusly: {Cleaned['Design'].iloc[0]} is the best candidate.")
with (project_dir/"results"/'Summary.txt').open('w') as file:
    file.write(f"The following had the best Rank and was in the price range. Rank being determined by it's Factor of safety and Mass. Thusly: {Cleaned['Design'].iloc[0]} is the best candidate. The FoS is the Stress of something on it how much stress before it yields, and this one is the best as it's FoS is the within parameters and within budget. The following table is it's Stats: {Cleaned.iloc[0]}")
plt.figure(2)
plt.bar(Cleaned['Design'],Cleaned['Rank'])
plt.title("Rankings")
plt.xlabel("Designs")
plt.ylabel('Rank')
plt.show()
plt.savefig("results/final_figure_2.png")

#Create Figure 1: Mass [kg] vs Factor of Safety scatter plot with the FoS = 2.0 requirement shown.
#Create Figure 2: Safety_per_kg bar chart for feasible designs, ordered from best to worst.