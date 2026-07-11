# Project 02: Machine Learning Model — Predict & Evaluate

This project focuses on building, training, and evaluating machine learning classification models to predict survival outcomes using the **Titanic Dataset**.

---

## 📂 Project Structure
- `titanic.csv`: The raw training dataset containing passenger information.
- `titanic_classification.ipynb`: The primary Jupyter Notebook containing data preprocessing, feature engineering, model training, evaluation comparison, and confusion matrix.
- `plots/`: Directory containing high-resolution charts generated during execution:
  - `01_correlation_matrix.png`: Heatmap showing correlations between numerical features.
  - `02_confusion_matrix.png`: Confusion matrix for the best-performing model (Random Forest).

---

## 🚀 How to Run

### Option A: Run in Google Colab (Recommended)
1. Open [Google Colab](https://colab.research.google.com).
2. Click on the **Upload** tab.
3. Select and upload the `titanic_classification.ipynb` file from this project folder.
4. The notebook will run automatically and fetch the dataset directly from a public URL fallback. You do **not** need to upload `titanic.csv` manually.
5. Click **Runtime -> Run all**.

### Option B: Run Locally
1. Make sure you have python and the required packages installed:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn jupyter
   ```
2. Navigate to this directory and launch Jupyter Notebook:
   ```bash
   jupyter notebook titanic_classification.ipynb
   ```
3. Run all cells.

---

## 📊 Model Comparison Results

Three classification models were trained and evaluated on a 20% stratified test set. Below are the comparison results:

| Model | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | **0.8212** | **0.8033** | **0.7101** | **0.7538** |
| **Logistic Regression** | 0.7989 | 0.7619 | 0.6957 | 0.7273 |
| **K-Nearest Neighbors (KNN)** | 0.7933 | 0.7538 | 0.7101 | 0.7313 |

---

## 💡 Key Conclusion Summary

1. **Best Performer**: The **Random Forest Classifier** achieved the highest overall metrics, peaking with an F1-Score of **~0.754** and Accuracy of **~0.821**.
2. **Feature Influence**: Correlation analysis and feature importances confirmed that `Sex` (gender) and `Pclass` (social/economic status) are the two most powerful indicators of survival.
3. **Hyperparameter Control**: Setting `max_depth=6` for the Random Forest mitigated potential overfitting, ensuring robust generalization on the test set.
4. **Distance Constraints**: K-Nearest Neighbors was sensitive to scaling but achieved reasonable recall, though lower precision.
5. **Practical Value**: The ensemble method of Random Forest provides the most stable, reliable classification decisions.
