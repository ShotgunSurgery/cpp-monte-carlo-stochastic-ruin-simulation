import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv(
    "../database/collected_data.csv",
    header=None,
    names=["run_id", "final_amount", "last_survived_round", "ruined"],
)

max_rounds = 1000
total = len(df)

cumulative_ruin = np.zeros(max_rounds)

for _, row in df.iterrows():
    if row["ruined"] == 1:
        # ruin happened at this round
        cumulative_ruin[int(row["last_survived_round"]) - 1 :] += 1

cumulative_ruin_fraction = cumulative_ruin / total

plt.plot(range(1, max_rounds + 1), cumulative_ruin_fraction)

plt.xlabel("Round")
plt.ylabel("Fraction of universes ruined")
plt.title("Cumulative probability of ruin over time")

plt.ylim(0, 1)
plt.grid(True)

plt.show()
