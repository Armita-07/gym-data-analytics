from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Encode target
df["Membership_Type"] = le.fit_transform(df["Membership_Type"])

# Features for membership prediction
features_class = ["Age", "Gender", "Calories_Burned", "Workout_Type", "Branch"]
target_class = "Membership_Type"

X = df[features_class]
y = df[target_class]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
clf = RandomForestClassifier()
clf.fit(X_train, y_train)

# Predict
y_pred = clf.predict(X_test)

# Scores
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

accuracy, report