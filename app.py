import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Netflix Data Storytelling", layout="wide")

st.title("🎬 Netflix Data Storytelling App")

# Load Dataset
df = pd.read_csv("netflix_titles/netflix_titles.csv")

# Dataset Introduction
st.header("📌 Dataset Introduction")

st.write("""
This dataset contains Netflix Movies and TV Shows information.
It includes title, type, country, release year, rating, duration,
director, cast and other details.
""")

st.write("### Dataset Preview")
st.dataframe(df.head())

# Data Cleaning
st.header("🧹 Data Cleaning")

missing = df.isnull().sum()

st.write("Missing Values")
st.dataframe(missing[missing > 0])

df.fillna("Unknown", inplace=True)

st.success("Missing values handled successfully")

# EDA
st.header("📊 Exploratory Data Analysis")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Movies", len(df[df["type"] == "Movie"]))
col3.metric("TV Shows", len(df[df["type"] == "TV Show"]))

# Visualization 1
st.subheader("1. Movies vs TV Shows")

fig1 = px.pie(
    df,
    names="type",
    title="Movies vs TV Shows"
)

st.plotly_chart(fig1)

# Visualization 2
st.subheader("2. Content Released by Year")

year_df = df["release_year"].value_counts().reset_index()
year_df.columns = ["Year", "Count"]

fig2 = px.line(
    year_df.sort_values("Year"),
    x="Year",
    y="Count",
    title="Content Release Trend"
)

st.plotly_chart(fig2)

# Visualization 3
st.subheader("3. Top 10 Countries")

country_df = df["country"].value_counts().head(10).reset_index()
country_df.columns = ["Country", "Count"]

fig3 = px.bar(
    country_df,
    x="Country",
    y="Count",
    title="Top 10 Countries"
)

st.plotly_chart(fig3)

# Visualization 4
st.subheader("4. Content Ratings")

rating_df = df["rating"].value_counts().head(10).reset_index()
rating_df.columns = ["Rating", "Count"]

fig4 = px.bar(
    rating_df,
    x="Rating",
    y="Count",
    title="Content Ratings"
)

st.plotly_chart(fig4)

# Visualization 5
st.subheader("5. Top 10 Genres")

genre_df = df["listed_in"].value_counts().head(10).reset_index()
genre_df.columns = ["Genre", "Count"]

fig5 = px.bar(
    genre_df,
    x="Genre",
    y="Count",
    title="Top Genres"
)

st.plotly_chart(fig5)

# Insights
st.header("🔍 Insights & Findings")

st.write("""
1. Movies are more common than TV Shows on Netflix.
2. Content production increased significantly after 2015.
3. United States contributes the highest number of titles.
4. TV-MA is one of the most common content ratings.
5. Drama and International content are highly represented.
""")

# Conclusion
st.header("✅ Conclusion & Recommendations")

st.write("""
Netflix has rapidly expanded its content library over the years.
Movies dominate the platform, while TV Shows continue to grow.
The platform focuses heavily on international content and mature audiences.

Recommendation:
- Continue investing in international content.
- Expand TV Show production.
- Focus on high-performing genres such as Drama and Documentaries.
""")