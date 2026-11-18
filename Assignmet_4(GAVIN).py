# -*- coding: utf-8 -*-
"""
Created on Wed Oct 28 08:07:18 2026

@author: gstre
"""
#%% Imports Here:
import matplotlib.pyplot as plt
import numpy as np
#%% Classes Here:
class Material:
     def __init__(self, name, yield_MPa):
         self.name = name
         self.yield_MPa = yield_MPa
class Bracket:
     def __init__(self, area_mm2):
         self.area_mm2 = area_mm2
     def stress_MPa(self, force_N):
         return force_N / self.area_mm2
class LoadCase:
    def __init__(self, case_id, force_N):
        self.case_id = case_id
        self.force_N = force_N
class GraphNum:
    def __init__(self, case_id, force_N, fos):
        self.case_id = case_id
        self.force_N = force_N
        self.fos = fos
#%% Functions
def factor_of_safety(material, bracket, load_case):
    stress = bracket.stress_MPa(load_case.force_N)
    return material.yield_MPa / stress
def find_max_safe_force(material, bracket, required_fos, step_N):
    test_force =  0.1
    fos = factor_of_safety(material, bracket, LoadCase(1,test_force))
    while (fos > required_fos):
        test_force = test_force + step_N
        fos = factor_of_safety(material, bracket, LoadCase(1,test_force))
    test_force = test_force - step_N
    fos = factor_of_safety(material, bracket, LoadCase(1, test_force))
    return round(test_force), fos
def find_graph_points(material, bracket, required_fos, step_N):
    test_force =  0.1
    count = 0
    fos = factor_of_safety(material, bracket, LoadCase(count,test_force))
    graph_cases = [GraphNum(count, test_force, fos)]
    while (factor_of_safety(material, bracket, LoadCase(1,test_force)) > required_fos):
        test_force = test_force + step_N
        count = count + 1
        fos = factor_of_safety(material, bracket, LoadCase(count,test_force))
        graph_cases.append(GraphNum(count, test_force, fos))
    return graph_cases
#%%Design Inputs:
#These got put here due to the program not working if the variables are placed after all definitions and uses. -Knight.
material = Material("Steel A36", 250)
bracket = Bracket(90)
required_fos = 2.0
step_N = 50
#%% Main Here: 
max_force, lowest_fos = find_max_safe_force(material, bracket, required_fos, step_N)
graph_cases = find_graph_points(material, bracket, required_fos, step_N) 
print("The following was Given:\n Material:", material.name, ", Yield Strength:", material.yield_MPa,"MPa, Bracket Area:", bracket.area_mm2,", Required FoS:", required_fos, ", Searching Increment:", step_N, ",\n Maximum Force:", max_force, "N, Max Stress:", round(max_force / bracket.area_mm2,2), "MPa, FoS at Max:", round(lowest_fos,3), "2nd best force: ", round(max_force-step_N,3), ", 2nd best FoS:", round(factor_of_safety(material, bracket, LoadCase(1, max_force-step_N)), 3),"\n The graph produced by these results is as follows:")
y=[]
x=[]
x1 = np.linspace(0,max_force*1.05)
x2 = np.linspace(0,8)
for case in graph_cases:
    y.append(case.fos)
for case in graph_cases:
    x.append(case.force_N)

plt.plot(x,y,color='green', label='Calculated FoS')
plt.axhline(required_fos, color='blue',label='required FoS', ls = "dotted")
plt.plot(max_force, required_fos, marker = 'o', label = 'Max safe point')
plt.axvline(max_force, color='red', label = 'Max safe force', ls = "dotted")

plt.ylim(0,8)
plt.xlim(0,max_force*1.05)

plt.legend()
plt.xlabel('Force (N)')
plt.ylabel('Factor of Safety (FoS)')
plt.suptitle('Force vs. Factor of Safety')
plt.title(f"Area = {bracket.area_mm2} mm^2 | Yield = {material.yield_MPa} MPa | Stress at max safe load = {round(max_force / bracket.area_mm2,2)} MPa")

plt.show()