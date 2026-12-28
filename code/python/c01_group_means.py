import pandas as pd

dds = pd.read_csv("../data/dds.discr.csv")
dds = dds[dds["ethnicity"].isin(["Hispanic", "White not Hispanic"])]

print(dds.groupby("ethnicity")["expenditures"].agg(["count", "mean", "median"]).round(0))

# The same comparison within each age cohort
print(dds.pivot_table(index="age.cohort", columns="ethnicity",
                      values="expenditures", aggfunc="mean").round(0))
