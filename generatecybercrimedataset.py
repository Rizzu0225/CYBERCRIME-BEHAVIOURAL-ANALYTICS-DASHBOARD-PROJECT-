import pandas as pd
import random

# ---------- Dimension Values ----------

states = [
"Karnataka","Delhi","Maharashtra","Tamil Nadu","Telangana",
"Kerala","Uttar Pradesh","West Bengal","Rajasthan","Gujarat"
]

crime_types = [
"Blackmail",
"Fake Profile",
"Pornography",
"Stalking",
"Online Game Crime",
"Sextortion",
"Dating Scam",
"Fake Relationship",
"Photo Morphing"
]

motives = [
"Revenge",
"Greed",
"Fraud",
"Extortion",
"Prank",
"Disrupt",
"E-teasing"
]

age_groups = [
"Below 18",
"18-30",
"30-45",
"45-60",
"Above 60"
]

platforms = [
"Instagram",
"WhatsApp",
"Facebook",
"Dating App",
"Online Game",
"Telegram",
"Other"
]

sources = [
"Government",
"Survey",
"Simulated"
]

reporting_status_options = [
"Reported",
"Not Reported"
]

# ---------- Random Row Count ----------

num_rows = random.randint(300,500)

print("Generating", num_rows, "rows")

# ---------- Dataset Generation ----------

data = []

for i in range(1, num_rows + 1):

    crime = random.choice(crime_types)

    # Crime based impact
    if crime in ["Sextortion","Photo Morphing"]:
        severity = random.randint(4,5)
        emotional = random.randint(4,5)
        loss = random.randint(10000,50000)

    elif crime in ["Dating Scam","Fake Relationship"]:
        severity = random.randint(3,4)
        emotional = random.randint(3,5)
        loss = random.randint(5000,30000)

    else:
        severity = random.randint(1,3)
        emotional = random.randint(1,3)
        loss = random.randint(0,10000)

    row = {
        "Incident_ID": i,
        "State": random.choice(states),
        "Year": random.randint(2019,2023),
        "Crime_Type": crime,
        "Motive": random.choice(motives),
        "Age_Group": random.choice(age_groups),
        "Platform": random.choice(platforms),
        "Cases": random.randint(1,5),
        "Source": random.choice(sources),
        "Severity_Score": severity,
        "Financial_Loss": loss,
        "Reporting_Status": random.choice(reporting_status_options),
        "Emotional_Impact": emotional
    }

    data.append(row)

# ---------- Convert to DataFrame ----------

df = pd.DataFrame(data)

# ---------- Save Dataset ----------

df.to_csv("cybercrime_dataset.csv", index=False)

print("Dataset created successfully!")
