# Lab 2: Detecting Suspicious Login Activity Using Machine Learning

Course: ENSP355 AI in Cyber Security | K.R. Mangalam University
Name: _your name_  |  Roll No: _your roll no_

## Overview
A Decision Tree classifies login records as Normal or Suspicious, and K-Means groups similar records.
The data is a small synthetic dataset (100 rows, no real accounts or networks).

## Files
- `Lab 2.csv`: input dataset
- `lab2_login_ml.py`: full code for Q1 to Q6
- `Lab2_Login_ML_Result.csv`: cleaned data with cluster column
- `confusion_matrix.png`, `feature_importance.png`: charts
- `requirements.txt`: Python packages

## Results
- Cleaning: 0 missing values, 0 duplicates, 100 rows
- Split: 75 training rows, 25 testing rows (stratified, random_state=42)
- Decision Tree (max_depth=4): accuracy 88%, confusion matrix [[19, 0], [3, 3]]
- No false alarms, but 3 of 6 suspicious logins were missed (false negatives)
- Feature importance: login_hour 0.41, failed_logins 0.39, download_mb 0.19, new_device 0.00
- K-Means (k=2): cluster 0 (all new-device logins) has 13 of 37 suspicious; cluster 1 has 12 of 63

| failed_logins | login_hour | new_device | download_mb | Prediction |
|---|---|---|---|---|
| 0 | 10 | 0 | 45 | Normal |
| 8 | 2 | 1 | 180 | Suspicious |
| 2 | 23 | 1 | 900 | Suspicious |

## Limitations
Small dataset (only 25 suspicious rows), so results vary with the split. Flagged and borderline logins should be reviewed by a human analyst.

## How to run
```
pip install -r requirements.txt
python lab2_login_ml.py
```
