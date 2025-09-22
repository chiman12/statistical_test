\# Statistical Comparison of Metaheuristic Algorithms (t-test)

This project implements a \*\*manual Student’s t-test\*\* to statistically compare the performance of different metaheuristic algorithms:  

\- \*\*PSO\*\* (Particle Swarm Optimization)  

\- \*\*GA\*\* (Genetic Algorithm)  

\- \*\*ABC\*\* (Artificial Bee Colony)  

\- \*\*SA\*\* (Simulated Annealing)  

\- \*\*GWO\*\* (Grey Wolf Optimizer)  

The goal is to test if the performance differences between \*\*PSO\*\* (baseline) and other algorithms are statistically significant.

\## 1–2: Imports

\- \*\*Line 1\*\*: `numpy` for numerical computations (mean, variance).  

\- \*\*Line 2\*\*: `sqrt` from `math` for square root calculation.  

\- \*\*Line 3\*\*: `t` from `scipy.stats` to compute the t-distribution cumulative probability.

\## 5–9: Data

Lines 5–9: Define performance results (objective function values) of each algorithm as lists.  

\## 11–12: Grouping Data

Line 11: Store all algorithm results in a dictionary for easier iteration:

groups = {"PSO": PSO, "GA": GA, "ABC": ABC, "SA": SA, "GWO": GWO}

\## 14–29: Manual t-test Function

The function calculate\_t\_p\_manual(group1, group2) computes the t-value and p-value between two groups.

\## 31–36: Comparison Against PSO

Lines 31–36: Compare all algorithms against PSO.

A dictionary ps\_based\_t\_p\_results stores results.

For each method, the function calculate\_t\_p\_manual() is called.

\## 31–36: Display Results

Lines 39–41: Print results in a formatted way:

PSO vs GA: t-value = -0.5432, p-value = 0.6012.

Each line gives:

t-value: how different the two group means are (in standard errors).

p-value: probability that observed difference is due to chance.

If p < 0.05, the difference is statistically significant.

If p ≥ 0.05, the difference is not statistically significant.

\## Summary
Lines 5–12: Define algorithm performance data.

Lines 14–29: Function to compute Welch’s t-test manually.

Lines 31–36: Compare PSO with GA, ABC, SA, and GWO.

Lines 39–41: Print t-values and p-values for each comparison.
