import pandas as pd

df = pd.read_csv("retail_sales.csv")

df['Imputation_Method'] = "None"

for index, row in df[df['SalesAmount'].isnull()].iterrows():
    category = row['ProductCategory']
    region = row['Region']
    
    regional_median = df[(df['ProductCategory']==category) & 
                         (df['Region']==region)]['SalesAmount'].median()
    
    if pd.notnull(regional_median):
        df.at[index, 'SalesAmount'] = regional_median
        df.at[index, 'Imputation_Method'] = "Regional_Median"
    else:
        category_median = df[df['ProductCategory']==category]['SalesAmount'].median()
        df.at[index, 'SalesAmount'] = category_median
        df.at[index, 'Imputation_Method'] = "Category_Median"

df.to_csv("cleaned_retail_sales.csv", index=False)

print(df['Imputation_Method'].value_counts())