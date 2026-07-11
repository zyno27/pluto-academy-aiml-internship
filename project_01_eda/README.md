# Project 01: Exploratory Data Analysis & Insights Report

This project focuses on performing an **Exploratory Data Analysis (EDA)** on the **Netflix Movies & TV Shows Dataset** to discover trends, patterns, and insights.

---

## 📂 Project Structure
- `netflix_titles.csv`: The raw dataset containing catalog information.
- `netflix_eda.ipynb`: The primary Jupyter Notebook with all python code, visualizations, and documentation.
- `plots/`: Directory containing high-resolution charts generated from the data:
  - `01_pie_distribution.png`: Catalog distribution (Movies vs. TV Shows).
  - `02_bar_countries.png`: Top 10 content producing countries.
  - `03_line_trend.png`: Trend of content added over the years.
  - `04_histogram_duration.png`: Distribution of movie durations.
  - `05_scatter_year_duration.png`: Movie duration vs. release year scatter plot.
  - `06_heatmap_additions.png`: Heatmap of content added by month & day of week.

---

## 🚀 How to Run

### Option A: Run in Google Colab (Recommended)
1. Open [Google Colab](https://colab.research.google.com).
2. Click on the **Upload** tab.
3. Select and upload the `netflix_eda.ipynb` file from this project folder.
4. The notebook will run automatically and fetch the dataset directly from a public URL fallback. You do **not** need to upload `netflix_titles.csv` manually.
5. Click **Runtime -> Run all**.

### Option B: Run Locally
1. Make sure you have python and the required packages installed:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter
   ```
2. Navigate to this directory and launch Jupyter Notebook:
   ```bash
   jupyter notebook netflix_eda.ipynb
   ```
3. Run all cells.

---

## 📊 Summary of Insights

### 1. Catalog Split
Movies constitute **69.6%** of Netflix's total catalog, while TV Shows account for **30.4%**. Despite massive investments in episodic series, movies represent the core volume of Netflix's listings.

### 2. Geographic Focus
The United States is the primary producer of content on Netflix (over 3,600 titles), followed by India (over 1,000 titles) and the United Kingdom.

### 3. Growth Trends
Content additions peaked in **2019** for Movies and **2020** for TV Shows. The rate of movie additions decreased in 2021, which highlights shifts in distribution and licensing dynamics.

### 4. Duration Standardization
Most Netflix movies have a runtime between **90 and 100 minutes**, forming a classic bell-shaped distribution.

### 5. Drop Schedules
Netflix drops the overwhelming majority of its catalog additions on **Fridays** across all months of the year, strategically timing new releases to align with weekend binging schedules.

---

## 💡 Surprising Finding: Declining Movie Durations
The correlation and scatter analysis between the release year of movies and their duration shows a clear downward trend from the 1960s to the 2020s. Standard runtimes are shorter today than in earlier decades, indicating adaptation to modern short-form viewing preferences and the popularity of concise features/documentaries.
