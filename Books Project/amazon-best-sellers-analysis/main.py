import pandas as pd

df = pd.read_csv('bestsellers.csv')

#get the first 5 rows of the spreadsheet
print(df.head())

#get the shape of the spreadsheet
print(df.shape)

#get the column names of the spreadsheet
print(df.columns)
#get summary stats for each column
print(df.describe())

#allows to chagne made directly into the orignal dataframe
df.drop_duplicates(inplace=True)

#renaming the columns
df.rename(columns={"Name": "Title", "Year":"Publication Year", "User Rating": "Rating" }, inplace=True)

#converting the data types
df["Price"] = df["Price"].astype(float)

#analyzing the author popularity 
author_counts = df['Author'].value_counts()
print(author_counts)


#average rating by genre
avg_rating_by_genre = df.groupby("Genre")["Rating"].mean()
print(avg_rating_by_genre)

#Exporting the top selling authors to a CSV file
author_counts.head(10).to_csv("top_authors.csv")

#exporting average rating by genere to a CSV file
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")

