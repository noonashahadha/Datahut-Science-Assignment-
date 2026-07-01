
import pandas as pd


# ________LOAD RAW DATA________

df = pd.read_csv('products_raw.csv')

print('=' * 50)
print('RAW DATA LOADED')
print('=' * 50)

print(f'Total Products: {len(df)}')


# ________REMOVE DUPLICATE PRODUCT URLs________

before = len(df)

df = df.drop_duplicates(subset=['Product URL'])

after = len(df)

print(f'\nDuplicate URLs Removed: {before - after}')


# ________CREATE DISCOUNT COLUMNS________

df['discount_amount'] = (df['MRP / Original Price'] - df['Sale Price'])

df['discount_pct'] = (df['discount_amount'] / df['MRP / Original Price']) * 100

df['discount_pct'] = df['discount_pct'].round(2)

print(f'\nDiscount columns created.')


# ________VALIDATION________

print(f'\nMissing Values')

print(df.isnull().sum())

invalid_prices = (df['Sale Price'] > df['MRP / Original Price']).sum()

print(f'\nProducts with Sale Price > MRP: {invalid_prices}')

discounted = (df['Sale Price'] < df['MRP / Original Price']).sum()
full_price = (df['Sale Price'] == df['MRP / Original Price']).sum()

print(f'\nDiscounted Products: {discounted}')
print(f'Full Price Products: {full_price}')


# ________SAVE CLEAN DATA________

df.to_csv("products_clean.csv", index=False)

print(f'\nproducts_clean.csv saved successfully.')