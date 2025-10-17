import pandas as pd
from extract import df_raw

df_raw['Name'] = df_raw['Name'].str.title()

df_raw['Email'] = df_raw['Email'].fillna('No Email').str.lower()

df_raw['Age'] = df_raw['Age'].replace('N/A', pd.NA)

df_raw['Age'] = pd.to_numeric(df_raw['Age'])

mean_age = df_raw['Age'].mean()

df_raw['Age'] = df_raw['Age'].fillna(round(mean_age)).astype(int)

print(f"----------Transformation Complete {pd.DataFrame.shape(df_raw)}")


df_raw['Country'] = df_raw['Country'].str.strip().str.title()
df_raw['Country'] = df_raw['Country'].fillna('Unknown')
df_raw['Country'] = df_raw['Country'].replace('', 'Unknown')
df_raw['Country'] = df_raw['Country'].str.replace('usa', 'USA', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('us', 'USA', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('united states', 'USA', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('uk', 'UK', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('united kingdom', 'UK', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('can', 'Canada', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('canada', 'Canada', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('australia', 'Australia', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('aus', 'Australia', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('india', 'India', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('ind', 'India', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('germany', 'Germany', regex=False)
df_raw['Country'] = df_raw['Country'].str.replace('de', 'Germany', regex=False)
