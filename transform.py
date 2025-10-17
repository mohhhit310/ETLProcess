# ...existing code...
import pandas as pd
from extract import df_raw

df_raw['Name'] = df_raw['Name'].fillna('').str.title().replace('', pd.NA)

df_raw['Email'] = df_raw['Email'].fillna('No Email').str.lower()

df_raw['Age'] = df_raw['Age'].replace('N/A', pd.NA)

df_raw['Age'] = pd.to_numeric(df_raw['Age'], errors='coerce')

mean_age = df_raw['Age'].mean()

df_raw['Age'] = df_raw['Age'].fillna(int(round(mean_age))).astype(int)

print(f"----------Transformation Complete {df_raw.shape}")
# ...existing code...
# Replace the Country block with more reliable mapping
_country = df_raw['Country'].fillna('').astype(str).str.strip().str.lower()
_country = _country.replace('', 'unknown')

_mapping = {
    'usa': 'USA', 'us': 'USA', 'united states': 'USA',
    'uk': 'UK', 'united kingdom': 'UK',
    'can': 'Canada', 'canada': 'Canada',
    'australia': 'Australia', 'aus': 'Australia',
    'india': 'India', 'ind': 'India',
    'germany': 'Germany', 'de': 'Germany'
}

df_raw['Country'] = _country.map(_mapping).fillna(_country.str.title())
df_raw['Country'] = df_raw['Country'].replace('Unknown', 'Unknown')
# ...existing code...