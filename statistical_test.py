# -*- coding: utf-8 -*-
"""
Created on Sun Dec  1 09:55:17 2024

@author: chaim
"""

import numpy as np
from math import sqrt
from scipy.stats import t

# Données
PSO = [206148.2, 2088358, 4229389, 6369432, 8486171]
GA = [218446.8, 2090316, 4276903, 6411725, 8506627]
ABC = [237932, 2197290, 4324872, 6459886, 8581861]
SA = [261188.2, 2219201, 4380082, 6483659, 8619568]
GWO = [236099.8, 2112371, 4317221, 6441364, 8544292]

# Groupes
groups = {"PSO": PSO, "GA": GA, "ABC": ABC, "SA": SA, "GWO": GWO}

# Fonction pour calculer t-value et p-value
def calculate_t_p_manual(group1, group2):
    n1, n2 = len(group1), len(group2)
    mean1, mean2 = np.mean(group1), np.mean(group2)
    var1, var2 = np.var(group1, ddof=1), np.var(group2, ddof=1)
    
    # Statistique t
    t_value = (mean1 - mean2) / sqrt((var1 / n1) + (var2 / n2))
    
    # Degrés de liberté
    df = ((var1 / n1 + var2 / n2)**2) / (((var1 / n1)**2 / (n1 - 1)) + ((var2 / n2)**2 / (n2 - 1)))
    
    # p-valeur bilatérale
    p_value = 2 * (1 - t.cdf(abs(t_value), df))
    
    return t_value, p_value

# Comparer chaque groupe par rapport à PSO
ps_based_t_p_results = {}
for method, group in groups.items():
    if method != "PSO":  # Pas besoin de comparer PSO avec lui-même
        t_val, p_val = calculate_t_p_manual(groups["PSO"], group)
        ps_based_t_p_results[f"PSO vs {method}"] = (t_val, p_val)

# Affichage des résultats
for comparison, (t_val, p_val) in ps_based_t_p_results.items():
    print(f"{comparison}: t-value = {t_val:.4f}, p-value = {p_val:.4f}")

