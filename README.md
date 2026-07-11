# Pluto Academy AI & ML Internship Submissions

This workspace contains the complete codebase, notebook deliverables, and reports for the two projects required by the **Pluto Academy AI & ML Internship Program**.

---

## 📁 Repository Directory Structure

```text
pluto_academy_internship/
├── README.md                           # Main submission guide (this file)
├── download_data.py                    # Setup script to download datasets
├── project_01_eda/                     # Project 1 Directory
│   ├── README.md                       # Project 1 Report & Run Instructions
│   ├── netflix_eda.ipynb               # Jupyter Notebook with full EDA & 6 plots
│   ├── netflix_titles.csv              # Netflix Movies & TV Shows dataset
│   └── plots/                          # Saved high-resolution figures
│       ├── 01_pie_distribution.png
│       ├── 02_bar_countries.png
│       ├── 03_line_trend.png
│       ├── 04_histogram_duration.png
│       ├── 05_scatter_year_duration.png
│       └── 06_heatmap_additions.png
└── project_02_ml/                      # Project 2 Directory
    ├── README.md                       # Project 2 Report & Model Metrics Comparison
    ├── titanic_classification.ipynb    # Jupyter Notebook with 3 models & evaluation
    ├── titanic.csv                     # Titanic Passenger Survival dataset
    └── plots/                          # Saved high-resolution figures
        ├── 01_correlation_matrix.png
        └── 02_confusion_matrix.png
```

---

## 🛠️ Step-by-Step Submission Procedures

To submit your projects to Pluto Academy and receive your certificate, follow the instructions below to upload your work to **Google Colab** and **GitHub**.

### Step 1: Upload Jupyter Notebooks to Google Colab
Pluto Academy requires Google Colab links set to `Anyone with link can view`.
1. Go to [Google Colab](https://colab.research.google.com).
2. Click **File -> Upload notebook**.
3. Upload `project_01_eda/netflix_eda.ipynb`.
4. Once open, click the **Share** button (top-right corner).
5. Under **General access**, change the restriction to **Anyone with the link** and set role as **Viewer**.
6. Click **Copy link** and save it for the submission form.
7. Repeat the same process (steps 2 to 6) for `project_02_ml/titanic_classification.ipynb`.

> [!NOTE]
> The code in these notebooks is designed to download dataset files directly from public URLs if they are not present locally. Therefore, they will run out-of-the-box in Google Colab without requiring you or the evaluator to upload the CSV files to the Colab environment.

---

### Step 2: Push the Project Folder to GitHub
Pluto Academy requires a public GitHub repository.

1. Open your terminal (or Command Prompt / PowerShell) and navigate to the project directory:
   ```bash
   cd "C:\Users\adith\.gemini\antigravity\scratch\pluto_academy_internship"
   ```
2. Initialize a new Git repository:
   ```bash
   git init
   ```
3. Add all files to the staging area:
   ```bash
   git add .
   ```
4. Commit the files:
   ```bash
   git commit -m "Initial commit: Complete Pluto Academy AI/ML projects"
   ```
5. Go to [GitHub](https://github.com) and log in. Click **New** to create a new repository:
   - **Repository name**: `pluto-academy-aiml-internship` (or any name you prefer)
   - **Public/Private**: Select **Public** (mandatory for evaluation)
   - Do **not** initialize with a README, `.gitignore`, or license.
   - Click **Create repository**.
6. Copy the git remote command from GitHub and paste it into your terminal:
   ```bash
   git remote add origin https://github.com/YOUR_GITHUB_USERNAME/pluto-academy-aiml-internship.git
   git branch -M main
   git push -u origin main
   ```
   *(Be sure to replace `YOUR_GITHUB_USERNAME` with your actual GitHub username!)*

---

### Step 3: Complete the Submission Form
Open the [Pluto Academy Submission Google Form](https://forms.gle/AVjDk51he5zYAHWY7) and fill out the details:
- **Project 01 — GitHub repo link**: Provide the public repository link (e.g. `https://github.com/username/pluto-academy-aiml-internship`)
- **Project 01 — Google Colab notebook link**: Copy and paste the Colab link you got in Step 1.
- **Project 02 — GitHub repo link**: Provide the same repository link (since both projects are in the same repository).
- **Project 02 — Google Colab notebook link**: Copy and paste the Colab link you got in Step 1.
- **Project 02 — Screenshot of your 3-model comparison table**: You can capture a screenshot of the comparison table inside the notebook (or from `project_02_ml/README.md`) and upload it.
- **Full Name & Enrollment Email**: Fill in your personal details.
- **Brief note (3–5 lines) on the most interesting finding from each project**:
  - *Project 01*: "It was surprising to see the duration of movies on Netflix showing a clear downward trend over the decades (from the 1960s to 2021). The scatter plot and trend line showed standard movie runtimes concentrated around 90-100 minutes today, reflecting changing viewer attention spans."
  - *Project 02*: "The Random Forest Classifier outperformed the Logistic Regression and KNN baselines, achieving an accuracy of ~82%. Gender and ticket class (Pclass) were identified as the strongest predictors of survival, which aligns with historical accounts of evacuation priorities."
