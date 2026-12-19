import pandas as pd 
df=pd.read_csv("movies.csv")
# print(df.shape)
# print(df.columns)
# print(df.industry.unique())
# print(df.language.unique())
# print(df.industry.value_counts())
# print(df.language.value_counts())
# df_new=df[["title","imdb_rating","unit"]]
# print(df_new)
# print()
# print(df)

new=df[(df.release_year>=2000)&(df.release_year<2010)]
# print(new)
new_a=df[df.studio=="Marvel Studios"]
print(new_a)
# print(df.studio.unique())