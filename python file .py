# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# pandas used for data analysis and manipulation
# Numpy Used for numerical calculations and math operations along with handling missing values
# matplotlib used for data visualization like bar plots, scatter plots, histogram
# seaborn used for statistical visualization


# 1.Load dataset - loading the dataset to bring raw data into python file and df function is used to store the result of function we called


df = pd.read_excel("Reports and Dashboards Data3.xlsx")


# 2.Data Overview

print("Shape of dataset:", df.shape)
# df.shape is a Pandas DataFrame attribute.

print("\nMissing values:\n", df.isnull().sum())
# df.isnull() creates a boolean DataFrame of the same shape as df.
# .sum() when applied to this boolean DataFrame Treats True as 1 and False as 0.


# 3.Summary Statistics

numeric_cols = ["Age (In Years)", "Body Mass Index (BMI)", 
                "Serum FSH value (In IU/L)", "Serum AMH value (In pmol/L)", 
                "Value of antral follicle count", "Serum estradiol value (in pmol/L)"]

print("\nSummary Statistics:\n", df[numeric_cols].describe())

# numeric_cols = [...] - This line defines a list of column names that we want to analyze - These are the numeric variables in our IVF dataset:- Age (years) BMI, Serum FSH, Serum AMH, Antral Follicle Count (AFC), Serum Estradiol.
# df[numeric_cols] selects only the columns listed in numeric_cols.
# .describe()- The Pandas describe() method generates summary statistics for numeric data.
# count - number of non-missing values mean,standard deviation, min, quartile, median, max
# The label "Summary Statistics:" makes the output easier to read.


# 4. Distribution Plots

for col in numeric_cols:
    plt.figure(figsize=(6,4))
    sns.histplot(df[col].dropna(), kde=True, bins=30)
    plt.title(f"Distribution of {col}")
    plt.show()

# "for" loop is used to go through each column name in the list one by one
#  plt.figure(figsize=(6,4)) - Sets up a plotting canvas with size 6x4 inches.
# sns.histplot - Seaborn function to plot a histogram.
# plt.title - Adds a title to the plot for clarity.
# plt.show() - Displays the plot on screen.


# 5. Correlation Analysis

plt.figure(figsize=(10,8))
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

# plt.figure- Creates a new Matplotlib figure for plotting 
# figsize=(10,8) sets the width to 10 inches and height to 8 inches.
# - .corr() computes the correlation matrix: Each cell shows the Pearson correlation coefficient between two variables. Values range from -1 to +1: +1 → perfect positive correlation (both increase together). -1 → perfect negative correlation (one increases, the other decreases). 0 → no linear relationship. 


# 6. Outcome Analysis

outcomes = ["Outcome", "Pregnancy outcome"]

for outcome in outcomes:
    if outcome in df.columns:
        plt.figure(figsize=(6,4))
        sns.boxplot(x=df[outcome], y=df["Age (In Years)"])
        plt.title(f"Age vs {outcome}")
        plt.show()

        plt.figure(figsize=(6,4))
        sns.boxplot(x=df[outcome], y=df["Serum AMH value (In pmol/L)"])
        plt.title(f"AMH vs {outcome}")
        plt.show()


#  outcomes[] - Creates a list of outcome variables from your dataset
# for outcome in outcomes - loop through each outcome variable one by one
# sns.boxplot - draws a boxplot using seaborn


# 7. Grouped Analysis

categorical_cols = ["Method of fertilization", "Type of stimulation protocol", 
                    "Type of embryo transferred", "Was donor gamate used?", 
                    "Religion", "Tribe"]

for cat in categorical_cols:
    if cat in df.columns:
        grouped = df.groupby(cat)["Outcome"].value_counts(normalize=True).unstack().fillna(0)
        print(f"\nGrouped Analysis by {cat}:\n", grouped)
        grouped.plot(kind="bar", stacked=True, figsize=(8,5))
        plt.title(f"Outcome Distribution by {cat}")
        plt.ylabel("Proportion")
        plt.show()


# indication_col = "..." - variable stores the column name in the dataframe
# df.groupby(indication_col) - groups the dataset by indication type.
# "Clinical pregnancy...", "Live Birth" - selects only the outcome columns.
# mean() - calculates the average outcome rate for each indication group
# grouped.plot(kind="bar", figsize=(8,5))- Creates a bar chart of the grouped results.
# plt.ylabel("Proportion")- Labels the y-axis as “Proportion”












