# Breast cancer progression after day 99

Given the first 99 days of treatment records, which patients are likely to experience progression sooner? This project produces one relative risk score per patient for the [Novartis Kaggle competition](https://www.kaggle.com/competitions/novartis-breastcancer). Higher means earlier predicted progression. Scores are ranks, not probabilities or clinical recommendations.

**[Read the illustrated project guide](Day99_Guide.pdf)** · [Run the revised notebook](Novartis_Day99.ipynb) · [Inspect the original baseline](Original_baseline.ipynb)

## Run on Kaggle

1. Join the competition and attach its data to a Kaggle notebook. Import Novartis_Day99.ipynb.
2. Check that DATA_DIR points to the directory containing train.csv, test.csv, sample_submission.csv and the train and test subfolders. Keep internet off. CPU is sufficient.
3. Run all cells. Compare the five fold scores, mean and standard deviation, then inspect the SHAP feature ranking.
4. The last cell chooses the highest mean score by default. Save and run all, confirm submission.csv has USUBJID and prediction, then submit the saved version on Kaggle.

## What changed

| Original experiment | Saved pooled out-of-fold C-index |
|---|---:|
| Patient columns | 0.6203 |
| Eight additional tables | 0.6220 |
| Top 60 features | 0.6332 |
| Top 60 plus Ridge blend | 0.6351 |

The last two scores may be optimistic because feature selection used outcomes across folds. Ridge also ignored censoring. The archived notebook preserves the original code with outputs removed. Use the revised notebook for new work.

The revised pipeline summarizes visits through day 99, filters features inside each training split and compares three XGBoost Cox variants, penalized Cox regression and a rank blend. Compare **All** against **Base** for the contribution of extra records, then **Clean trees** against **All** for the combined effect of filtering and imputation. The revised mean fold score differs from the original pooled score. Selecting the best of five candidates can itself introduce optimism.

Inspired by [Merzhevich et al. (2025)](https://doi.org/10.1007/978-3-031-95841-0_50). Their time-specific analysis pooled two studies. Here registry-only validation cannot measure the clinical trial half of Kaggle scoring.

## Local smoke test

From the repository root in a fresh Python environment run

```sh
python -m pip install -r requirements.txt
python smoke_test.py
```

This executes the revised notebook code and idea on simulated tables, checks a planted risk signal and verifies reversed submission ordering. The CSV stays in a temporary directory. No competition records or predictions are included. Revised competition scores are pending a Kaggle run.
