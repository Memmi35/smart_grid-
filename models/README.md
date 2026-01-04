# Models Directory

This directory should contain your ML models and data files.

## Required Files

Place the following files in this directory:

### ML Models
- `lstm_DS_SEP_OC.h5` - Trained LSTM model
- `gru_DS_SEP_OC.h5` - Trained GRU model (optional)
- `scaler_DS_SEP_OC.pkl` - Data scaler for preprocessing

### Data Files
Create a `data/` subdirectory and place these files:
- `September_October_COMBINED_Final.csv` - Main dataset (5,887 records)
- `lstm_metrics_per_feature.csv` - LSTM per-feature performance metrics
- `lstm_model_summary.csv` - Overall LSTM model performance
- `gru_metrics_per_feature.csv` - GRU per-feature performance metrics
- `gru_model_summary.csv` - Overall GRU model performance

## Directory Structure

```
models/
├── lstm_DS_SEP_OC.h5
├── gru_DS_SEP_OC.h5
├── scaler_DS_SEP_OC.pkl
└── data/
    ├── September_October_COMBINED_Final.csv
    ├── lstm_metrics_per_feature.csv
    ├── lstm_model_summary.csv
    ├── gru_metrics_per_feature.csv
    └── gru_model_summary.csv
```

## File Sources

These files should be obtained from your Google Drive location:
`/content/drive/MyDrive/smart-grid/`

## Note

Large model files (*.h5, *.pkl) are excluded from version control via .gitignore.
You must add these files manually to run the application.
