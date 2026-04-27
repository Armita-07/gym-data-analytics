import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv(r"C:\Users\KIIT0001\Downloads\Gym_Dataset_60Days.csv")

# Selecting features
features = ["Age", "Gender", "Workout_Type", "Trainer", "Branch"]
target = "Calories_Burned"

# Label Encoding (for categorical columns)
le = LabelEncoder()
for col in ["Gender", "Workout_Type", "Trainer", "Branch"]:
    df[col] = le.fit_transform(df[col])

X = df[features]
y = df[target]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

mae, r2