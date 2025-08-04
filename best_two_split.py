import pandas as pd

def find_best_consecutive_attack_days(csv_path, time_col='Stime', label_col='Label', cat_col='attack_cat'):
    print(f"[INFO] Reading dataset: {csv_path}")
    df = pd.read_csv(csv_path, low_memory=False)

    # Convert timestamp to datetime and extract calendar day
    df['datetime'] = pd.to_datetime(df[time_col], unit='s')
    df['day'] = df['datetime'].dt.date

    print("[INFO] Calculating daily stats...")
    daily_stats = df.groupby('day').agg(
        total_flows=(label_col, 'count'),
        attack_flows=(label_col, 'sum'),
        unique_attacks=(cat_col, lambda x: x.dropna().nunique())
    )
    daily_stats['attack_ratio'] = daily_stats['attack_flows'] / daily_stats['total_flows']
    daily_stats = daily_stats.sort_index()  # Sort by date

    # Find best strictly consecutive day pair
    best_score = (-1, -1)  # (attack_ratio, attack_type_count)
    best_pair = (None, None)
    days = list(daily_stats.index)

    print("[INFO] Searching for best 2-day attack window...")
    for i in range(len(days) - 1):
        d1, d2 = days[i], days[i + 1]

        # Ensure consecutive days
        if (pd.to_datetime(d2) - pd.to_datetime(d1)).days != 1:
            continue

        total = daily_stats.loc[d1, 'total_flows'] + daily_stats.loc[d2, 'total_flows']
        attacks = daily_stats.loc[d1, 'attack_flows'] + daily_stats.loc[d2, 'attack_flows']
        attack_ratio = attacks / total

        attack_type_sum = daily_stats.loc[d1, 'unique_attacks'] + daily_stats.loc[d2, 'unique_attacks']
        score = (attack_ratio, attack_type_sum)

        if score > best_score:
            best_score = score
            best_pair = (d1, d2)

    if best_pair[0] and best_pair[1]:
        print("\n[✓] Best 2 consecutive attack-rich days:")
        print(f"     → Day 1: {best_pair[0]}")
        print(f"     → Day 2: {best_pair[1]}")
        print(f"     → Combined Attack Ratio: {round(float(best_score[0]), 4)}")
        print(f"     → Combined Unique Attack Types: {best_score[1]}")
    else:
        print("[✗] No valid consecutive day pair found.")

    return best_pair, daily_stats

# =================== MAIN EXECUTION ===================
if __name__ == "__main__":
    csv_path = "/home/csegpuserver/Tarun/nps-lab/NPS_Lab/data/processed/UNSW_NB15_full.csv"  # Modify if file is elsewhere
    find_best_consecutive_attack_days(csv_path)