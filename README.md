# Breast cancer progression after day 99

Given the first 99 days of treatment records, which patients are likely to experience progression sooner? This project produces one relative risk score per patient for the [Novartis Kaggle competition](https://www.kaggle.com/competitions/novartis-breastcancer). Higher means earlier predicted progression. Scores are ranks, not probabilities or clinical recommendations.

## V8 experiment

[Open Day99_V8.ipynb](Day99_V8.ipynb) to test a target above 0.75. Saved registry results from the same 15 validation folds are V4 **0.64266**, V6 **0.64227** and V7 **0.63162**. V8 has passed synthetic checks only. Its Kaggle score is pending.

1. Import V8 in a private competition notebook, attach the Novartis data and keep internet disabled. Use CPU. Leave both optional paths empty for the primary run.
2. Run all and compare the V4 control with 0.64266. Check the paired gains, wins and seed scores in the final cell. V8 equally weights V4, regularized pair ranking with stumps, timeline stumps, and a correction trained on inner out-of-fold ranks. Masked reconstruction and subgroup interactions are fitted inside training partitions.
3. Review the prediction preview and confirm the export name. The default is V8 even if it underperforms. To switch, edit EXPORT in the final cell. Save and run all before submitting. Kaggle evaluates hidden patients separately. No competition data or saved predictions belong in source control.

Optional TabPFN adds a separate four-horizon comparison and blend. Supply trusted, compatible local classifier weights and offline dependencies only after verifying license and competition terms. This optional path has not been tested. See [Prior Labs](https://github.com/PriorLabs/TabPFN) for setup.

Run `python -m pip install -r requirements.txt` and `python test_v8.py` for a synthetic regression check. The test runs in a temporary directory and checks V4 reproduction, missing records, medication transitions, all 15 folds and reversed test ID order. Synthetic scores do not estimate competition performance.

## Background

**[Read the illustrated project guide](Day99_Guide.pdf)** · [Run the revised notebook](Novartis_Day99.ipynb) · [Inspect the original baseline](Original_baseline.ipynb)

## Earlier Day 99 workflow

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

## Local CV Results (5-Fold Stratified, Day 99 Leak-Free)
| Model | Mean C-index | Std |
| --- | :---: | :---: |
| **Clean trees (XGBoost)** | **0.6353** | 0.0235 |
| Blend (Clean trees + Clean Cox) | 0.6352 | 0.0200 |
| All features (8 tables) | 0.6213 | 0.0240 |
| Clean Cox | 0.6156 | 0.0138 |
| Base (patient table only) | 0.6142 | 0.0180 |
