import pandas as pd

def preprocess_unsw_dataset(
    input_csv='data/processed/UNSW_NB15_full.csv',
    output_csv='data/processed/unsw_qos_flat.csv',
    start_time_col='Stime',
    end_time_col='Ltime',
    bin_interval=15  # seconds
):
    # === 1. Load
    df = pd.read_csv(input_csv)
    print(f"[INFO] Loaded dataset with shape: {df.shape}")

    # === 2. Convert timestamps to datetime
    for col in [start_time_col, end_time_col]:
        if col in df.columns:
            df[f'{col}_datetime'] = pd.to_datetime(df[col], unit='s')
        else:
            raise KeyError(f"[ERROR] Missing timestamp column: {col}")

    # === 3. Restrict to first day (optional for speed)
    min_time = df[f'{start_time_col}_datetime'].min()
    max_time = min_time + pd.Timedelta(days=1)
    df = df[df[f'{start_time_col}_datetime'] < max_time].copy()

    # === 4. Time binning (temporal slicing)
    df['time_bin'] = (df[start_time_col] // bin_interval).astype(int)

    # === 5. Fill missing numeric values
    num_cols = df.select_dtypes(include=['number']).columns
    df[num_cols] = df[num_cols].fillna(0)

    # === 6. Fix proto/state types
    for col in ['proto', 'state']:
        if col in df.columns:
            df[col] = df[col].astype(str)
        else:
            raise KeyError(f"[ERROR] Missing column: {col}")

    # === 7. Fix missing labels
    if 'attack_cat' in df.columns and 'Label' in df.columns:
        df.loc[df['attack_cat'].isna() & (df['Label'] == 0), 'attack_cat'] = 'Normal'

    # === 8. Rename QoS fields (if needed)
    df = df.rename(columns={
        'Sjit': 'sjit',
        'Djit': 'djit',
        'smeansz': 'smean',
        'dmeansz': 'dmean'
    })

    # === 9. Save cleaned dataframe
    df.to_csv(output_csv, index=False)
    print(f"[SUCCESS] Preprocessed flow-level data saved to: {output_csv}")
    print(f"[INFO] Unique time bins: {df['time_bin'].nunique()}")

    return df

# === Run ===
if __name__ == '__main__':
    preprocess_unsw_dataset()