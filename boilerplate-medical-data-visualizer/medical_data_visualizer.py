import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Import data
medical_df = pd.read_csv('medical_examination.csv')

# Add 'overweight' column
# Add 'overweight' column
bmi_threshold = 25
height_in_meters = medical_df['height'] / 100
bmi_values = medical_df['weight'] / (height_in_meters ** 2)
medical_df['overweight'] = (bmi_values > bmi_threshold).astype(int)

# Normalize data by making 0 always good and 1 always bad. If the value of 'cholestorol' or 'gluc' is 1,
# make the value 0. If the value is more than 1, make the value 1.
cholesterol_threshold = 1
glucose_threshold = 1
medical_df['cholesterol'] = (medical_df['cholesterol'] > cholesterol_threshold).astype(int)
medical_df['gluc'] = (medical_df['gluc'] > glucose_threshold).astype(int)


# Draw Categorical Plot
def draw_cat_plot():
    # Create DataFrame for cat plot using `pd.melt` using just the values from 'cholesterol', 'gluc', 'smoke',
    # 'alco', 'active', and 'overweight'.
    categorical_columns = ['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
    melted_df = pd.melt(medical_df, id_vars=['cardio'], value_vars=categorical_columns)

    # Group and reformat the data to split it by 'cardio'. Show the counts of each feature. You will have to rename
    # one of the collumns for the catplot to work correctly.
    grouped_data = melted_df.groupby(['cardio', 'variable', 'value']).size().reset_index()
    categorical_plot_df = grouped_data.rename(columns={0: 'total'})

    # Draw the catplot with 'sns.catplot()'
    categorical_plot = sns.catplot(data=categorical_plot_df, kind="bar", x="variable", y="total", hue="value", col="cardio")
    figure = categorical_plot.fig

    # Do not modify the next two lines
    figure.savefig('catplot.png')
    return figure


# Draw Heat Map
def draw_heat_map():
    # Clean the data
    blood_pressure_filter = medical_df['ap_lo'] <= medical_df['ap_hi']
    height_lower_bound = medical_df['height'].quantile(0.025)
    height_upper_bound = medical_df['height'].quantile(0.975)
    weight_lower_bound = medical_df['weight'].quantile(0.025)
    weight_upper_bound = medical_df['weight'].quantile(0.975)
    
    height_filter = (medical_df['height'] >= height_lower_bound) & (medical_df['height'] <= height_upper_bound)
    weight_filter = (medical_df['weight'] >= weight_lower_bound) & (medical_df['weight'] <= weight_upper_bound)
    
    cleaned_medical_df = medical_df[blood_pressure_filter & height_filter & weight_filter]

    # Calculate the correlation matrix
    correlation_matrix = cleaned_medical_df.corr()

    # Generate a mask for the upper triangle
    upper_triangle_mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))

    # Set up the matplotlib figure
    heatmap_figure, heatmap_axes = plt.subplots(figsize=(16, 9))

    # Draw the heatmap with 'sns.heatmap()'
    sns.heatmap(correlation_matrix, mask=upper_triangle_mask, square=True, linewidths=0.5, annot=True, fmt="0.1f")

    # Do not modify the next two lines
    heatmap_figure.savefig('heatmap.png')
    return heatmap_figure