# CORD-19 Data Analysis & Streamlit App
# Author: [Your Name]
# Date: [Today]
# Description: This script loads, cleans, analyzes, visualizes the CORD-19 dataset,
# and builds a simple Streamlit app for interactive exploration.

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import streamlit as st

# ----------------------------
# Part 1: Load & Explore Data
# ----------------------------

# Load the metadata.csv file (adjust path if needed)
df = pd.read_csv(r"C:\Users\HP 840\Downloads\metadata.csv\metadata.csv")

# Show basic info
st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

st.subheader("Dataset Overview")
st.write("Shape of dataset:", df.shape)
st.write(df.head(5))

# ----------------------------
# Part 2: Cleaning & Preparation
# ----------------------------

# Convert publish_time column to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Create abstract word count column
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Drop rows without title or publish_time
df_clean = df.dropna(subset=['title', 'publish_time'])

# ----------------------------
# Part 3: Data Analysis
# ----------------------------

st.subheader("Missing Values Check")
st.write(df_clean.isnull().sum())

# Slider for year range
min_year = int(df_clean['year'].min())
max_year = int(df_clean['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))

# Filter dataset by selected years
filtered = df_clean[(df_clean['year'] >= year_range[0]) & (df_clean['year'] <= year_range[1])]

st.subheader("Sample Data")
st.write(filtered[['title','journal','year']].head(10))

# ----------------------------
# Part 4: Visualizations
# ----------------------------

# Publications by year
st.subheader("Publications Over Time")
year_counts = filtered['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals
st.subheader("Top Journals")
top_journals = filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Word cloud of titles
st.subheader("Word Cloud of Paper Titles")
text = " ".join(filtered['title'].dropna().astype(str))
if text:
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
    plt.figure(figsize=(10,6))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    st.pyplot(plt)

# ----------------------------
# Part 5: Reflection
# ----------------------------

st.subheader("Reflection")
st.write("""
- Most papers were published in 2020–2021, reflecting peak COVID-19 research activity.  
- The dataset contains missing values, especially in abstracts and journals, which we handled.  
- Word clouds revealed frequent terms in paper titles (e.g., COVID-19, SARS-CoV-2).  
- This project taught me how to clean real-world data, visualize patterns, and build an interactive app using Streamlit.  
""")
