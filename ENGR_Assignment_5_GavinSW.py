# -*- coding: utf-8 -*-
"""
Created on Fri Nov  6 17:05:03 2026

@author: gstre

Assignment 5 for ENGR222
"""
#%% Variable Defaults
yield_MPa = 250
area_mm2 = 90
required_fos = 2.0
start_force_N = 1000
stop_force_N = 15000
step_force_N = 500
#%%Imports(Part 1/8):
import numpy as np
import pandas as pd
from scipy import optimize
import matplotlib.pyplot as plt
import math
import statistics
from pathlib import Path
#%%NumPy Engineering Sweep (Part 3/8):
#Gavin: I did this before step 2, so I had variables to play with and get the mean, median, and whatever else.
forces_N = np.arange(start_force_N,stop_force_N+step_force_N,step_force_N)
stress_MPa = forces_N / area_mm2
fos = yield_MPa / stress_MPa

print("\nNumPy's following Functions:")
print("np.mean(forces_N)",np.mean(forces_N))
print("np.median(forces_N)",np.median(forces_N))
print("np.min(fos)",np.min(fos))
print("np.max(fos)",np.max(fos),)
print("np.argmin(stress_MPa)",np.argmin(stress_MPa))
print("np.argmax(stress_MPa)",np.argmax(stress_MPa))
print("np.round(stress_MPa[5],3)",np.round(stress_MPa[5],3))
print("np.where(fos >= required_fos, ""Pass"", ""Revise"")\n",np.where(fos >= required_fos, "Pass", "Revise"))

#%%Using Functions (Part 2/8):
print("\nStatistics's following Functions:")
print("Statics.mean(fos)",statistics.mean(fos))
print("statistics.median(fos)",statistics.median(fos))
print("statistics.stdev(fos): ",statistics.stdev(fos))

print("\nMath's Following Functions:")
print("math.sqrt(area_mm2)", math.sqrt(area_mm2))
print("math.ciel(forces_N[1])", math.ceil(forces_N[1]))

print("\nPath's Directory:")
Path('results').mkdir(exist_ok=True)
#%%pandas DataFrame and Analysis (Part 4/8):
df = pd.DataFrame({
    "Force_N":forces_N,
    "Stress_MPa":stress_MPa,
    "FoS":fos
})
df["Status"] = np.where(df["FoS"] >= required_fos, "Pass", "Revise")

print("\nThe first few Panda data frame information:\n", df.head(5))
print("\nThe last few Panda data frame information:\n", df.tail(5))
print("DataFrame Shape is:\n", df.shape)
print("DataFrame columns are:\n", df.columns)
print("DataFrame described:\n", df.describe())
print("DataFrame selected [FoS]:\n", df["FoS"])
print("DataFrame .loc to FoS > 2.0:\n", df.loc[df["FoS"] > required_fos])
print("DataFrame organized by force_N:\n", df.sort_values("Force_N"))
df.to_csv("results/safe_cases.csv", index=False)
print("Pandas to re-open the CSV:\n", pd.read_csv("results/Output_A5_GSW.csv").head(2))
#%%SciPy Numerical Solution (Part 5/8):
def fos_equation(force_N):
 stress_MPa = force_N / area_mm2
 return yield_MPa / stress_MPa - required_fos
critical_force_N = optimize.brentq(
 fos_equation,
 start_force_N,
 stop_force_N
)
print("SciPy critical force:", critical_force_N, "N which is a continuous calculation. Checking in between the steps making it more exact.")
print("df critical force:", df[df["Status"] == "Pass"].tail(1)["Force_N"].to_string(index=False), "N which is a discrete calculation. Not checking in between the steps making it less exact.")
#The df checking is checking the values We know, but SciPy checks inbetween.-Gavin
#%%Matplotlib Visulization (Part 6/8)
#I Chose to flip it so it's Force_N as X and FoS as Y, so that plotting the axhline required FoS actually works.
plt.plot(df["Force_N"],df["FoS"], label='FoS/Force_N')
plt.axhline(required_fos, label='Required FoS')
plt.scatter(critical_force_N,required_fos, label='Largest Safe Force')
plt.annotate(f'({critical_force_N},{required_fos})', (critical_force_N,required_fos), textcoords='offset points',xytext=(0,10), ha='left', label=None)
plt.xlabel("Forces in N")
plt.ylabel("Factors of Safeties (FoS-s)")
plt.title("Design Stress Test Results (Forces, FoS)")
plt.grid(True)
plt.legend()
plt.savefig("results/fos_plot.png")
plt.show()
#%%Engineering Decision and Files (Part 7/8):
output = pd.DataFrame({
    "Yield Strength (MPa):": yield_MPa,
    "Bracket Area (mm^2):": area_mm2,
    "Required FoS:": required_fos,
    "Largest Tested Force (N):": df["Force_N"].tail(1).to_string(index=False),
    "Largest Safe Discrete Force: (N):": df[df["Status"] == "Pass"].tail(1)["Force_N"],
    "Stress at Safe Force: (MPa):": df[df["Status"] == "Pass"].tail(1)["Stress_MPa"],
    "FoS at Safe Force:": df[df["Status"] == "Pass"].tail(1)["FoS"],
    "SciPy critical force (N):": critical_force_N,
    "CSV saved to:": "results/safe_cases.csv",
    "Plot saved to:": "results/fos_plot.png"
})
print("--- Design Summary ---\n\n")
print(output.set_index("Yield Strength (MPa):").transpose())