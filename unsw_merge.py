import pandas as pd
import os

# Step 1: List your CSV file paths
file_paths = [
    "data/raw/UNSW-NB15_1.csv",
    "data/raw/UNSW-NB15_2.csv",
    "data/raw/UNSW-NB15_3.csv",
    "data/raw/UNSW-NB15_4.csv"
]

# Step 2: Define correct column headers (49 total)
columns = [
    "srcip", "sport", "dstip", "dsport", "proto", "state", "dur", "sbytes", "dbytes",
    "sttl", "dttl", "sloss", "dloss", "service", "Sload", "Dload", "Spkts", "Dpkts",
    "swin", "dwin", "stcpb", "dtcpb", "smeansz", "dmeansz", "trans_depth", "res_bdy_len",
    "Sjit", "Djit", "Stime", "Ltime", "Sintpkt", "Dintpkt", "tcprtt", "synack", "ackdat",
    "is_sm_ips_ports", "ct_state_ttl", "ct_flw_http_mthd", "is_ftp_login", "ct_ftp_cmd",
    "ct_srv_src", "ct_srv_dst", "ct_dst_ltm", "ct_src_ltm", "ct_src_dport_ltm",
    "ct_dst_sport_ltm", "ct_dst_src_ltm", "attack_cat", "Label"
]

# Step 3: Load and merge all CSVs (no header in original files)
dfs = [pd.read_csv(f, header=None) for f in file_paths]
merged_df = pd.concat(dfs, ignore_index=True)

# Step 4: Set column names
merged_df.columns = columns

# Step 5: Save cleaned dataset
output_path = "data/processed/UNSW_NB15_full.csv"
merged_df.to_csv(output_path, index=False)

print(f"[SUCCESS] Merged dataset saved to: {output_path}")
print(f"📦 Total rows: {merged_df.shape[0]}, Columns: {merged_df.shape[1]}")
