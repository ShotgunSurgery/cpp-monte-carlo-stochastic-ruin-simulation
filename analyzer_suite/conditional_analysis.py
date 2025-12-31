import pandas as pd

df = pd.read_csv(
    "../database/collected_data.csv",
    header=None,
    names=["run_id", "final_amount", "last_survived_round", "ruined"],
)

ruined = df[df["ruined"] == 1]
survived = df[df["ruined"] == 0]

print("RUINED GROUP")
print("count:", len(ruined))
print("avg final capital:", ruined["final_amount"].mean())
print("avg survival time:", ruined["last_survived_round"].mean())
print()

print("SURVIVED GROUP")
print("count:", len(survived))
print("avg final capital:", survived["final_amount"].mean())
print("avg survival time:", survived["last_survived_round"].mean())
