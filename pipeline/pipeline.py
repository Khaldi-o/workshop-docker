import sys
import pandas as pd

print ('arguments : ', sys.argv)
month = int(sys.argv[1])
df = pd.DataFrame({"day": [1,2,3], "passengers": ["Omar", "Alex", "Flen"]})
df["month"] = month
print (f'hello {sys.argv[1]}')
print (f'helloo {sys.argv[0]}')

df.to_parquet(f"output__{month}.parquet")

print(df.head())