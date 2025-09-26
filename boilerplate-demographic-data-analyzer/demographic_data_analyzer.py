import pandas as pd

def calculate_demographic_data(print_data=True):
    # Read data from file
    demographic_df = pd.read_csv('adult.data.csv')

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = demographic_df['race'].value_counts()

    # What is the average age of men?
    male_filter = demographic_df['sex'] == 'Male'
    average_age_men = round(demographic_df[male_filter]['age'].mean(), 1)

    # What is the percentage of people who have a Bachelor's degree?
    bachelors_filter = demographic_df['education'] == 'Bachelors'
    total_people = demographic_df.shape[0]
    percentage_bachelors = round(demographic_df[bachelors_filter].shape[0] / total_people * 100, 1)

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    # What percentage of people without advanced education make more than 50K?
    advanced_education_mask = demographic_df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    high_salary_mask = demographic_df['salary'] == '>50K'

    higher_education_rich = round((advanced_education_mask & high_salary_mask).sum() / advanced_education_mask.sum() * 100, 1)
    lower_education_rich = round((~advanced_education_mask & high_salary_mask).sum() / (~advanced_education_mask).sum() * 100, 1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = demographic_df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    min_hours_mask = demographic_df['hours-per-week'] == min_work_hours

    rich_percentage = round((min_hours_mask & high_salary_mask).sum() / min_hours_mask.sum() * 100, 1)

    # What country has the highest percentage of people that earn >50K?
    high_salary_by_country = demographic_df[high_salary_mask]['native-country'].value_counts()
    total_by_country = demographic_df['native-country'].value_counts()
    country_rich_percentage = (high_salary_by_country / total_by_country * 100).sort_values(ascending=False)

    highest_earning_country = country_rich_percentage.index[0]
    highest_earning_country_percentage = round(country_rich_percentage.iloc[0], 1)

    # Identify the most popular occupation for those who earn >50K in India.
    india_high_salary_filter = (demographic_df['native-country'] == 'India') & high_salary_mask
    top_IN_occupation = demographic_df[india_high_salary_filter]['occupation'].value_counts().index[0]

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }