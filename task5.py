import pandas as pd
import matplotlib.pyplot as plt


print("Loading dataset...")

# Load required columns only
columns = [
    "Severity",
    "Start_Time",
    "Weather_Condition",
    "State"
]

df = pd.read_csv(
    "US_Accidents_March23.csv",
    usecols=columns
)

print("Dataset Loaded Successfully!")

print(df.head())

print("\nDataset Shape:")
print(df.shape)


# Convert Start_Time safely
df["Start_Time"] = pd.to_datetime(
    df["Start_Time"],
    format="mixed",
    errors="coerce"
)

# Remove rows where date conversion failed
df = df.dropna(subset=["Start_Time"])


# Extract hour from time
df["Hour"] = df["Start_Time"].dt.hour


# --------------------------------
# 1. Accident Severity Analysis
# --------------------------------

severity = df["Severity"].value_counts()

plt.figure(figsize=(8,5))
severity.plot(kind="bar")

plt.title("Accident Severity Distribution")
plt.xlabel("Severity Level")
plt.ylabel("Number of Accidents")

plt.tight_layout()
plt.savefig("severity_analysis.png", dpi=300)
plt.show()


# --------------------------------
# 2. Weather Condition Analysis
# --------------------------------

weather = df["Weather_Condition"].value_counts().head(10)

plt.figure(figsize=(10,5))
weather.plot(kind="bar")

plt.title("Top 10 Weather Conditions During Accidents")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("weather_analysis.png", dpi=300)
plt.show()


# --------------------------------
# 3. Accident Time Analysis
# --------------------------------

hour = df["Hour"].value_counts().sort_index()

plt.figure(figsize=(10,5))
hour.plot(
    kind="line",
    marker="o"
)

plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")

plt.grid(True)

plt.tight_layout()
plt.savefig("time_analysis.png", dpi=300)
plt.show()


# --------------------------------
# 4. State-wise Accident Analysis
# --------------------------------

states = df["State"].value_counts().head(10)

plt.figure(figsize=(10,5))
states.plot(kind="bar")

plt.title("Top 10 States With Most Accidents")
plt.xlabel("State")
plt.ylabel("Number of Accidents")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("state_analysis.png", dpi=300)
plt.show()


print("\nAnalysis Completed Successfully!")
print("All graphs saved successfully.")
