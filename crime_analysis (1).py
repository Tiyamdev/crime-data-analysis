import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the crime dataset from a local CSV file
crimes = pd.read_csv("crimes.csv", dtype={"TIME OCC": str})

# Preview the dataset
print(crimes.head())

# Extract the hour from the TIME OCC column
crimes["HOUR OCC"] = crimes["TIME OCC"].str[:2].astype(int)

# Preview the dataset with the new hour column
print(crimes.head())

# Find the hour with the highest frequency of crimes
crime_hours = crimes["HOUR OCC"].value_counts()
peak_crime_hour = int(crime_hours.idxmax())

print("Hour with the highest crime frequency:", peak_crime_hour)

# Plot crime frequency by hour
sns.countplot(data=crimes, x="HOUR OCC")
plt.title("Crime Frequency by Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Crimes")
plt.tight_layout()
plt.show()

# Filter crimes committed between 10 PM and 3:59 AM
night_time = crimes[crimes["HOUR OCC"].isin([22, 23, 0, 1, 2, 3])]

# Find the area with the highest number of nighttime crimes
night_crime_counts = night_time.groupby("AREA NAME")["HOUR OCC"].count()
peak_night_crime_location = night_crime_counts.idxmax()

print(
    "Area with the highest number of nighttime crimes:",
    peak_night_crime_location
)

# Create age groups for crime victims
age_bins = [0, 17, 25, 34, 44, 54, 64, np.inf]
age_labels = ["0-17", "18-25", "26-34", "35-44", "45-54", "55-64", "65+"]

crimes["Age Bracket"] = pd.cut(
    crimes["Vict Age"],
    bins=age_bins,
    labels=age_labels
)

# Count crimes in each victim age group
victim_ages = crimes["Age Bracket"].value_counts().sort_index()

print("Crimes by victim age group:")
print(victim_ages)
