import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# === Load Dataset ===
df = pd.read_csv('data/processed/unsw_qos_grouped.csv')  # Adjust path if needed
print("✅ Dataset Loaded!")
print("📐 Shape of dataset:", df.shape)
print("\n📋 Column names:\n", df.columns.tolist())

# === Step 1: Basic Info ===
print("\n📊 Dataset info:")
print(df.info())

print("\n🔍 Null values:")
print(df.isnull().sum())

# === Step 2: Label Distribution ===
print("\n🎯 Label distribution:")
print(df['Label'].value_counts())

# === Step 3: Attack Type Distribution ===
if 'attack_cat' in df.columns:
    print("\n🛡️ Attack category distribution:")
    print(df['attack_cat'].value_counts())

# === Step 4: QoS-Related Features ===
qos_features = ['Sload', 'Dload', 'sloss', 'dloss', 'Sintpkt', 'Dintpkt', 'Sjit', 'Djit', 'tcprtt', 'synack', 'ackdat']
print("\n📡 QoS Feature Statistics:")
print(df[qos_features].describe())

# === Step 5: Correlation Matrix ===
print("\n🔗 Correlation Matrix:")
corr = df[qos_features].corr()
plt.figure(figsize=(12, 8))
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Correlation of QoS Features")
plt.tight_layout()
plt.show()

# === Step 6: Distinct Protocol/Service Values ===
print("\n🔢 Distinct protocol values:", df['proto'].unique())
print("🔢 Distinct service values:", df['service'].unique())

# === Step 7: Port-like Features (proxy analysis) ===
print("\n📦 Port-related feature analysis:")
if 'ct_src_dport_ltm' in df.columns:
    print("Top ct_src_dport_ltm values:")
    print(df['ct_src_dport_ltm'].value_counts().head(10))
    print("Unique ct_src_dport_ltm count:", df['ct_src_dport_ltm'].nunique())

if 'ct_dst_sport_ltm' in df.columns:
    print("\nTop ct_dst_sport_ltm values:")
    print(df['ct_dst_sport_ltm'].value_counts().head(10))
    print("Unique ct_dst_sport_ltm count:", df['ct_dst_sport_ltm'].nunique())

# === Step 8: Unique Flow Pattern Estimation ===
ip_flow_features = ['proto', 'state', 'service', 'smeansz', 'dmeansz']
df['flow_id'] = df[ip_flow_features].astype(str).agg('-'.join, axis=1)
print("\n📌 Number of unique IP-flow node candidates:", df['flow_id'].nunique())

# === Step 9: Attack Category Breakdown by Label ===
if 'attack_cat' in df.columns:
    print("\n📊 Attack vs Label distribution:")
    print(df.groupby('attack_cat')['Label'].value_counts())

# === Step 10: Class Balance Plot ===
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='Label', hue='attack_cat')
plt.title("Normal vs Attack Distribution by Category")
plt.xticks(ticks=[0, 1], labels=['Normal', 'Attack'])
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()
