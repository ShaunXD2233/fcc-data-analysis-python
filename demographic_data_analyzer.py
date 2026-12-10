import os
import pandas as pd


def calculate_demographic_data(print_data=True):
    filename = "adult.data" if os.path.exists("adult.data") else "adult.data.csv"

    column_names = [
        "age",
        "workclass",
        "fnlwgt",
        "education",
        "education-num",
        "marital-status",
        "occupation",
        "relationship",
        "race",
        "sex",
        "capital-gain",
        "capital-loss",
        "hours-per-week",
        "native-country",
        "salary",
    ]

    df = pd.read_csv(
        filename,
        header=None,
        names=column_names,
        skipinitialspace=True,
    )

    # 1. How many people of each race are represented in this dataset?
    race_count = df["race"].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df.loc[df["sex"] == "Male", "age"].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )

    # 4 & 5. Percentage with and without advanced education making >50K
    higher_ed_mask = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    lower_ed_mask = ~higher_ed_mask

    higher_education_rich = round(
        (df.loc[higher_ed_mask, "salary"] == ">50K").mean() * 100, 1
    )
    lower_education_rich = round(
        (df.loc[lower_ed_mask, "salary"] == ">50K").mean() * 100, 1
    )

    # 6. What is the minimum number of hours a person works per week?
    min_work_hours = int(df["hours-per-week"].min())

    # 7. Percentage of minimum-hour workers making >50K
    min_workers = df[df["hours-per-week"] == min_work_hours]
    rich_percentage = round(
        (min_workers["salary"] == ">50K").mean() * 100, 1
    )

    # 8. Country with highest percentage of >50K earners
    country_totals = df.groupby("native-country")["salary"].count()
    country_rich = (
        df[df["salary"] == ">50K"]
        .groupby("native-country")["salary"]
        .count()
    )
    country_rich_pct = (country_rich / country_totals * 100).dropna()

    highest_earning_country = country_rich_pct.idxmax()
    highest_earning_country_percentage = round(country_rich_pct.max(), 1)

    # 9. Most popular occupation for those who earn >50K in India
    india_rich_occupations = df.loc[
        (df["native-country"] == "India") & (df["salary"] == ">50K"),
        "occupation",
    ]
    top_IN_occupation = india_rich_occupations.value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(
            f"Percentage with higher education that earn >50K: {higher_education_rich}%"
        )
        print(
            f"Percentage without higher education that earn >50K: {lower_education_rich}%"
        )
        print(f"Min work time: {min_work_hours} hours/week")
        print(
            f"Percentage of rich among those who work fewest hours: {rich_percentage}%"
        )
        print(
            "Country with highest percentage of rich:", highest_earning_country
        )
        print(
            f"Highest percentage of rich people in country: {highest_earning_country_percentage}%"
        )
        print("Top occupations in India:", top_IN_occupation)

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }


if __name__ == "__main__":
    calculate_demographic_data()
