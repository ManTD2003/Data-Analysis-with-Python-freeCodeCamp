import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv("fcc-forum-pageviews.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.set_index('date')

# Clean data
lower_percentile = df['value'].quantile(0.025)
upper_percentile = df['value'].quantile(0.975)
clean_data_filter = (df['value'] >= lower_percentile) & (df['value'] <= upper_percentile)
df = df.loc[clean_data_filter]


def draw_line_plot():
    # Draw line plot
    line_plot_figure, line_plot_axes = plt.subplots(figsize=(32, 10), dpi=100)
    line_plot_axes.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    line_plot_axes.set_xlabel("Date")
    line_plot_axes.set_ylabel("Page Views")
    line_plot_axes.plot(df.index, df['value'], color='red')

    # Save image and return fig (don't change this part)
    line_plot_figure.savefig('line_plot.png')
    return line_plot_figure

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df_bar = df.resample('M').mean()
    df_bar = df_bar.reset_index()
    df_bar['date'] = pd.to_datetime(df_bar['date'])
    df_bar['Years'] = df_bar['date'].dt.year
    df_bar['Months'] = df_bar['date'].dt.month_name()
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    mapping = {month: i for i, month in enumerate(months)}
    key = df_bar['Months'].map(mapping)
    df_bar.iloc[key.argsort()]
    
    
    # Draw bar plot
    fig, ax = plt.subplots()
    df_bar.pivot_table(index='Years', columns=key, values='value', fill_value=0).plot(kind='bar', label='Months', stacked=False, figsize=(9,6), ax=ax)
    my_labels =  ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    plt.legend(labels=my_labels, title='Months')
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.tight_layout()
    
    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    box_plot_df = df.copy()
    box_plot_df.reset_index(inplace=True)
    box_plot_df['year'] = [date_value.year for date_value in box_plot_df.date]
    box_plot_df['month'] = [date_value.strftime('%b') for date_value in box_plot_df.date]

    # Draw box plots (using Seaborn)
    box_plot_figure, box_plot_axes = plt.subplots(1, 2, figsize=(32, 10), dpi=100)
    
    # Yearly boxplot với màu sắc khác nhau cho từng năm
    sns.boxplot(data=box_plot_df, x="year", y="value", ax=box_plot_axes[0], palette="Set2")
    box_plot_axes[0].set_title("Year-wise Box Plot (Trend)")
    box_plot_axes[0].set_xlabel("Year")
    box_plot_axes[0].set_ylabel("Page Views")
    
    # Monthly boxplot với màu sắc khác nhau cho từng tháng
    months_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    sns.boxplot(data=box_plot_df, x="month", y="value", order=months_order, ax=box_plot_axes[1], palette="Set1")
    box_plot_axes[1].set_title("Month-wise Box Plot (Seasonality)")
    box_plot_axes[1].set_xlabel("Month")
    box_plot_axes[1].set_ylabel("Page Views")

    # Save image and return fig (don't change this part)
    box_plot_figure.savefig('box_plot.png')
    return box_plot_figure