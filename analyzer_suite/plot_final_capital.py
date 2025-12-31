# this histogram is a delibrate applicaiton of survivorship bias as we threw away 98% of ruined once and are only analysing 2% that one
# so it analysis of the statergy "given they didn't ruin"

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "../database/collected_data.csv",
    header=None,
    names=["run_id", "final_amount", "last_survived_round", "ruined"],
)

survivors = df[df["final_amount"] > 0]["final_amount"]

plt.hist(survivors, bins=50)
plt.xlabel("Final capital (survivors only)")
plt.ylabel("Number of universes")
plt.title("Final capital distribution (survivors)")
plt.show()
