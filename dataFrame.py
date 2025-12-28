import pandas as pd


def load_and_clean_data():
    # -----------------------------
    # 1. Load CSV into DataFrame
    # -----------------------------

    df = pd.read_csv('zomato.csv')

    # -----------------------------
    # 2. Drop unwanted columns
    # -----------------------------

    df = df.drop(columns=['address', 'phone'],errors='ignore')

    # -----------------------------
    # 3. Rename columns
    # -----------------------------

    df = df.rename(columns={
        'rate': 'rating',
        'approx_cost(for two people)': 'approx_cost',
        'listed_in(type)': 'type'
    })

    # -----------------------------
    # 4. Remove rows with null 'name'
    # -----------------------------
    df = df.dropna(subset=['name'])

    # -----------------------------
    # 5. Fill NULL values with 'NA'
    # -----------------------------
    na_columns = [
        'online_order',
        'book_table',
        'location',
        'rest_type',
        'dish_liked',
        'cuisines',
        'type'
    ]

    df[na_columns] = df[na_columns].fillna('NA')

    # -----------------------------
    # 6. Replace NULL numeric values with 0
    # -----------------------------
    numeric_columns = ['rating', 'votes', 'approx_cost']
    df[numeric_columns] = df[numeric_columns].fillna(0)

    # -----------------------------
    # 7. Remove duplicate rows (keep first)
    # -----------------------------
    df = df.drop_duplicates(keep='first')

    # -----------------------------
    # 8. Remove rows containing 'RATED' or 'Rated'
    # -----------------------------
    filter_columns = [
        'name',
        'type',
        'approx_cost',
        'cuisines',
        'dish_liked',
        'rest_type',
        'location',
        'votes',
        'rating',
        'book_table'
    ]

    mask = df[filter_columns].astype(str).apply(
        lambda x: x.str.contains('rated', case=False, na=False)
    ).any(axis=1)

    df = df[~mask]

    # -----------------------------
    # 9. Filter 'online_order' to keep only 'Yes' or 'No'
    # -----------------------------
    df = df[df['online_order'].isin(['Yes', 'No'])]

    # -----------------------------
    # 10. Clean 'rating' column
    # -----------------------------
    # Replace 'NEW' and '-' with 0
    df['rating'] = df['rating'].replace(['NEW', '-'], 0)

    # Remove '/5' suffix if present and convert to float
    df['rating'] = df['rating'].astype(str).str.replace(r'/5', '', regex=True)
    df['rating'] = df['rating'].astype(float)

    # -----------------------------
    # 11. Clean 'name' column using regex
    # -----------------------------
    df['name'] = df['name'].str.replace(r'[Ãx][^A-Za-z]+', '', regex=True)

    # -----------------------------
    # 12. Export to CSV
    # -----------------------------
    df.to_csv('zomatocleaned.csv', index=False)    
    print("✅ Cleaned data exported to 'zomatocleaned.csv'")


    return df


