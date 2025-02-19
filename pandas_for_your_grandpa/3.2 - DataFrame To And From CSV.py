import pandas as pd
import numpy as np
import os

df = pd.DataFrame(
    {'id': np.arange(1000),
     "civtype": pd.Series(np.random.choice(["nomadic", "feudal", "tribal", "republic"], size=1000)),
     "leader": pd.Series(np.random.choice(["warmonger", "diplomatic", "businessperson", "religious", "shadow"],
                                          size=1000)),
     "religion": pd.Series(np.random.choice(["shamanic", "pagan", "dualistic", "demonic", "pantheistic"],
                                          size=1000)),
     "slavepop": np.random.randint(low=0, high=100000, size=1000),
     "freepop": np.random.randint(low=10, high=10000, size=1000),
     "noblepop": np.random.randint(low=1, high=1000, size=1000),
     "poptrait": pd.Series(np.random.choice(["industrious", "lazy", "docile", "agitators", "agrarian", "urban"],
                                            size=1000)),
     "prosperity": pd.Series(np.random.choice(['flourishing', 'rich', 'average', 'poor', 'destitute'], size=1000,
                                              replace=True)),
     "military": pd.Series(np.random.choice(['strong', 'average', 'weak'], size=1000, replace=True)),
     "special": pd.Series(np.random.choice(['hidden relics', 'heroic leader', 'mercenary traditions', 'powerful horses',
                                            'helped by the other side', 'access to precious metals', 'malefic forces'],
                                           size=1000, replace=True)),
     "destiny": pd.Series(np.random.choice(['ruins', 'regional power', 'minor vassal', 'empire', 'insignificant',
                                            'assimilated', 'center of learning'], size=1000, replace=True))
})

# DataFrame to .csv
print(df)
df.to_csv("civ.csv")
df.to_csv("civ-no-index.csv", index=False)  # Remove the index

# Return current work directory
print(os.getcwd())

# List content of directory
print(os.listdir())

# .csv to DataFrame
civ_df = pd.read_csv('civ-no-index.csv')
print(civ_df)
