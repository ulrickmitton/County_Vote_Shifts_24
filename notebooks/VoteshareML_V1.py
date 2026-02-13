### 
### Exploring pattern detection in vote swings
### Inspired by Autor et al (2013)
### Author: Ulrick Mitton
### Last Edit: 02/08/2026


import pandas as pd
import numpy as np
import censusdata
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Set display options
pd.set_option('display.max_columns', None)

# Creating county level elections dataframe
elections = pd.read_csv('../data/countypres_2000-2024.csv')