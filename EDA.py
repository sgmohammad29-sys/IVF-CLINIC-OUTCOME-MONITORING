# Import libraries

import pandas as pd
# pandas used for data analysis and manipulation

import numpy as np 
# Numpy Used for numerical calculations and math operations along with handling missing values

import matplotlib.pyplot as plt 
# matplotlib used for data visualization like bar plots, scatter plots, histogram

import seaborn as sns
# seaborn used for statistical visualization

# Load dataset - loading the dataset to bring raw data into python file and df function is used to store the result of function we called

df = pd.read_excel("Reports and Dashboards Data2.xlsx")

# Quick overview

print(df.head()) 
# shows first few rows on our dataset

print(df.info()) 
# provide how many rows and columns we have and missing values

print(df.describe(include='all')) 
# shows count,mean,standard deviation, min,max,quartiles


# 1. Data Cleaning

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_") 

# strip removes whitespace from a string
# lower converts all the characters in a string into lowercase
# replace part of string with something we input

# Convert numeric columns 

numeric_cols = ['age', 'bmi', 'amh_ng/ml', 'total_oocytes', 'm2_oocytes', 'embryos_formed']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# numeric_cols - The list of column names that are supposed to contain numeric values in our dataset 
# "for" loop is used to go through each column name in the list one by one
# df[col] - selects the column from your dataframe(df) by name
# pd.to_numeric() - converts column values into numeric datatypes
# coerce function is used to replace the null values with "NaN"

# Handle missing values

df.fillna({'result': 'Unknown'}, inplace=True)

# df.fillna - used to replace missing values
# {'result': 'Unknown'} is an dictionary that is used to replace the value in the result column with the word unknown

# 2. Descriptive Statistics

# Age distribution

plt.figure(figsize=(8,5))
# creates new plot diagram with size(8,5)

sns.histplot(df['age'], bins=20, kde=True)
#  sns.histplot - Seaborn function to plot a histogram.
#  df['age'] - Uses the age column from your dataset.
#  bins=20 - Divides the age range into 20 bars.

plt.title("Age Distribution of Patients")
plt.show()

# plt.title - Adds a title to the plot for clarity.

# plt.show() - Displays the plot on screen.
 
# BMI distribution

plt.figure(figsize=(8,5))
sns.histplot(df['bmi'], bins=20, kde=True, color='orange')
plt.title("BMI Distribution")
plt.show()

# sns.histplot - Seaborn function to plot a histogram.
# df['bmi'] - Uses the bmi column from your dataset.
# bins=20 - Divides the bmi range into 20 bars.

# AMH levels vs Age 

plt.figure(figsize=(8,5))
sns.scatterplot(x='age', y='amh_ng/ml', data=df, hue='result')
plt.title("AMH vs Age by IVF Outcome")
plt.show()

# Creates a new plotting canvas with a specific size 8 inches wide × 5 inches tall
# Scatter plot showing relationship between Age (x-axis) and AMH hormone levels (y-axis).
#  hue='result' - Colors the points based on IVF outcome i.e, result column


# 3. Outcome Monitoring

# Pregnancy outcomes count

plt.figure(figsize=(8,5))
sns.countplot(x='clinical_preg', data=df)
plt.title("Clinical Pregnancy Outcomes")
plt.show()

#  Count plot - Bar chart showing the frequency of each category in clinical_preg.

# Cause of infertility vs pregnancy

plt.figure(figsize=(10,6))
sns.countplot(x='cause', hue='clinical_preg', data=df)
plt.xticks(rotation=45)
plt.title("Cause of Infertility vs Clinical Pregnancy")
plt.show()

# Count plot grouped by cause of infertility.
# x='cause' - Categories on the x-axis 
# hue='clinical_preg' - Bars are split by pregnancy outcome i.e,pregnant or not. It lets you compare pregnancy rates across different infertility causes.

# 4. Correlation Analysis

plt.figure(figsize=(10,8))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap of IVF Parameters")
plt.show()

# df[numeric_cols] - Selects only the numeric columns we defined earlier like age, BMI, AMH, oocytes, embryos formed.

# corr() - Calculates the correlation matrix between these numeric variables.

# sns.heatmap - Seaborn function to plot the correlation matrix as a heatmap.
# annot=True - Displays the actual correlation values inside each cell.
# cmap="coolwarm" - Sets the color scheme


# 5. Advanced Monitoring

# Group by age bands

df['age_band'] = pd.cut(df['age'], bins=[20,25,30,35,40,45], labels=['20-25','26-30','31-35','36-40','41-45'])
preg_by_age = df.groupby('age_band')['clinical_preg'].mean()

plt.figure(figsize=(8,5))
preg_by_age.plot(kind='bar', color='green')
plt.title("Clinical Pregnancy Rate by Age Band")
plt.ylabel("Pregnancy Rate")
plt.show()

# plt.figure(figsize=(8,5)) - Sets up a plotting canvas with size 8×5 inches.
# preg_by_age.plot(kind='bar', color='green')- Plots the pregnancy rates by age band as a bar chart.
# kind='bar' - Creates vertical bars.
# color='green' - Bars are colored green.
# plt.title("Clinical Pregnancy Rate by Age Band")- Adds a descriptive title to the chart.
# plt.ylabel("Pregnancy Rate")- Labels the y-axis as Pregnancy Rate i.e, percentage or proportion of pregnancies.
# plt.show()- Displays the chart.

