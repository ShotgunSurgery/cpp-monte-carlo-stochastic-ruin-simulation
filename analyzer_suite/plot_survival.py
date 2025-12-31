# this histogram shows us that players in a lot of universes went backurupt early (histogram is peaking to left), and only a small fraction
# actually win it (tail at the extream right (corresponding to line on 10000)), time here is amplifing risk, the players at the end you
# did not ruin are bacause there is a set limit, we cannot infer safety, skill, or robustness from observed survivors

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "../database/collected_data.csv",
    header=None,
    names=["run_id", "final_amount", "last_survived_round", "ruined"],
)

survival = df["last_survived_round"]

plt.hist(survival, bins=50)

plt.xlabel("Last survived round")
plt.ylabel("Number of universes")
plt.title("Distribution of survival time")

plt.show()
