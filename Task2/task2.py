import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
file_name = 'D:/coding/python/Task2/IMDb Movies India.csv'  

if not os.path.exists(file_name):
    raise FileNotFoundError(f"File '{file_name}' not found. Make sure it's in the same folder as this script.")

# Read the CSV with appropriate encoding
df = pd.read_csv(file_name, encoding='ISO-8859-1')

# ---------- Data Cleaning ---------- #

# Clean 'Year' column
df['Year'] = df['Year'].astype(str).str.extract(r'(\d{4})')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

# Clean 'Duration'
df['Duration'] = df['Duration'].astype(str).str.replace('min', '', regex=False).str.strip()
df['Duration'] = pd.to_numeric(df['Duration'], errors='coerce')

# Clean 'Votes'
df['Votes'] = df['Votes'].astype(str).str.replace(',', '', regex=False)
df['Votes'] = pd.to_numeric(df['Votes'], errors='coerce')

# Drop rows where Rating or Votes is missing
df = df.dropna(subset=['Rating', 'Votes'])

# Fill missing Duration with mean
if df['Duration'].isnull().sum() > 0:
    df['Duration'] = df['Duration'].fillna(df['Duration'].mean())

# ---------- EDA & Insights ---------- #

# 1. Best average rating year
yearly_avg_rating = df.groupby('Year')['Rating'].mean().sort_values(ascending=False)
print("\nBest Average Rating by Year:")
print(yearly_avg_rating.head(5))

# 2. Duration vs Rating plot
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='Duration', y='Rating', alpha=0.5)
plt.title("Movie Duration vs IMDb Rating")
plt.xlabel("Duration (minutes)")
plt.ylabel("IMDb Rating")
plt.grid(True)
plt.tight_layout()
plt.savefig("duration_vs_rating.png")
plt.close()

# 3. Top 10 Movies Overall
top_10 = df.sort_values(by='Rating', ascending=False).head(10)
print("\nTop 10 Movies Overall:")
print(top_10[['Name', 'Year', 'Rating']])

# 4. Top Movie per Year
print("\nTop Movie per Year by Rating:")
top_per_year = df.sort_values(['Year', 'Rating'], ascending=[True, False]).groupby('Year').first()
print(top_per_year[['Name', 'Rating']].tail(10))  # show last 10 years

# 5. Popular Movies per Year (Votes > 1000)
popular_per_year = df[df['Votes'] > 1000].groupby('Year').size()
plt.figure(figsize=(10, 5))
popular_per_year.plot(kind='bar')
plt.title("Popular Movies (Votes > 1000) per Year")
plt.ylabel("Count")
plt.xlabel("Year")
plt.tight_layout()
plt.savefig("popular_movies_per_year.png")
plt.close()

# 6. Top Voted+Rated Movie per Year
top_votes_rating = df.sort_values(['Year', 'Votes', 'Rating'], ascending=[True, False, False]) \
                     .groupby('Year').first()
print("\nTop Voted + Rated Movie per Year:")
print(top_votes_rating[['Name', 'Votes', 'Rating']].tail(10))

# 7. Top 10 Directors with Most Movies
if 'Director' in df.columns:
    top_directors = df['Director'].value_counts().head(10)
    plt.figure(figsize=(10, 5))
    sns.barplot(x=top_directors.values, y=top_directors.index, palette='Set2')
    plt.title("Top 10 Directors with Most Movies")
    plt.xlabel("Number of Movies")
    plt.ylabel("Director")
    plt.tight_layout()
    plt.savefig("top_10_directors.png")
    plt.close()
    print(f"\nTop Director: {top_directors.index[0]}")

# 8. Top 10 Actors with Most Movies
actor_columns = ['Actor 1', 'Actor 2', 'Actor 3']
existing_actors = [col for col in actor_columns if col in df.columns]
if existing_actors:
    actors = pd.concat([df[col] for col in existing_actors])
    top_actors = actors.value_counts().head(10)
    plt.figure(figsize=(10, 5))
    sns.barplot(x=top_actors.values, y=top_actors.index, palette='Set1')
    plt.title("Top 10 Actors with Most Movies")
    plt.xlabel("Number of Movies")
    plt.ylabel("Actor")
    plt.tight_layout()
    plt.savefig("top_10_actors.png")
    plt.close()
    print(f"Actor in Most Movies: {top_actors.index[0]}")

# 9. Top 10 Genres with Most Movies
if 'Genre' in df.columns:
    all_genres = df['Genre'].dropna().str.split(',').explode().str.strip()
    top_genres = all_genres.value_counts().head(10)
    plt.figure(figsize=(10, 5))
    sns.barplot(x=top_genres.values, y=top_genres.index, palette='cool')
    plt.title("Top 10 Movie Genres")
    plt.xlabel("Number of Movies")
    plt.ylabel("Genre")
    plt.tight_layout()
    plt.savefig("top_10_genres.png")
    plt.close()

print("\nAll analysis complete! Graphs saved as PNG files.")
