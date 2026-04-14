import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("combined_spam_dataset.csv")

# Convert labels (ham=0, spam=1)
data['label'] = data['label'].astype(str).str.lower().str.strip()
data['label'] = data['label'].map({'ham': 0, 'spam': 1})

# Remove rows with missing values
data = data.dropna(subset=['label', 'message'])

# Optional: Reset index (clean)
data = data.reset_index(drop=True)

# Split data
X = data['message']
y = data['label']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Convert text → numbers
vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# Predict
y_pred = model.predict(X_test_vec)

# Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

# Test custom message
msg = ["Congratulations! You won a free ticket. Call now!"]
msg_vec = vectorizer.transform(msg)
result = model.predict(msg_vec)

print("Custom Message Prediction:", "Spam" if result[0] == 1 else "Not Spam")