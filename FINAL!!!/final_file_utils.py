# -*- coding: utf-8 -*-
"""
Created on Wed Oct  7 08:37:09 2026

@author: gstre
"""
from pathlib import Path
import pandas as pd

def load_cases(project_dir):
    data_file = project_dir / "bracket_designs_FINAL.csv"
    return pd.read_csv(data_file)

def save_results(df, project_dir,name):
    results_dir = project_dir / "results"
    results_dir.mkdir(exist_ok=True)
    output_file = results_dir / f"{name}.csv"
    df.to_csv(output_file, index=False)