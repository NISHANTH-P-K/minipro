import pandas as pd

# Load datasets
email_data = pd.read_csv("email.csv")
sms_data = pd.read_csv("spam.csv", encoding='ISO-8859-1')

# Fix SMS dataset
sms_data = sms_data[['v1', 'v2']]
sms_data.columns = ['label', 'message']

# Display first few rows (for checking)
print("Email Dataset:\n", email_data.head())
print("\nSMS Dataset:\n", sms_data.head())

# Standardize column names (important)
email_data.columns = ["label", "message"]
sms_data.columns = ["label", "message"]

# Combine both datasets
combined_data = pd.concat([email_data, sms_data], ignore_index=True)

# Save combined dataset
combined_data.to_csv("combined_spam_dataset.csv", index=False)

print("\nDatasets combined successfully!")