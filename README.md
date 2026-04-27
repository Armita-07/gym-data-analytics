🏋️‍♂️ Gym Data Analytics & Prediction System

A complete data analytics case study on a 60-day real-world gym dataset covering member activity, trainer performance, revenue trends, and predictive modeling.
This project is designed to demonstrate end-to-end data analysis, business insights, and machine learning skills used in Data Analyst roles.

📌 Project Overview

This project analyzes a dataset of 680 records from 2 gym branches (KIIT Road & Patia).
It includes:

✔ Data cleaning & preprocessing
✔ Exploratory Data Analysis (EDA)
✔ Business insights
✔ Trainer & workout analytics
✔ Revenue analysis
✔ Machine learning models for prediction
✔ Visual dashboards & charts

This project was built using Python, Pandas, Matplotlib, Scikit-Learn, and Excel.

📂 Dataset Description
Dataset: Gym_Dataset_60Days.csv
Column	Description
Date	Check-in date
Member_ID	Unique member identifier
Age	Member age
Gender	M / F
Membership_Type	Monthly / Quarterly / Yearly
Package_Price	799 / 1999 / 4999
Trainer	Assigned trainer (Raj, Simran, etc.)
Workout_Type	Cardio, Strength, CrossFit, Yoga, Zumba
Check_In_Time	Time of entry
Calories_Burned	Calories burned during session
Payment_Mode	Cash / Card / UPI
Branch	KIIT Road / Patia
🧹 1. Data Cleaning

Performed using Python & Pandas:

Converted Date to datetime format

Checked for duplicates (none found)

Removed formatting inconsistencies

Ensured correct datatypes

Cleaned time column format

Validated calories, age, and price ranges

📊 2. Exploratory Data Analysis (EDA)
🔹 Key Visualizations Created

Gender distribution

Membership type distribution

Workout preference insights

Branch-wise customer footfall

Trainer performance comparison

Calories burned distribution

Daily check-ins trend

Revenue contribution by membership

🔹 Sample Insights

Yearly memberships generated ~65% of total revenue

Cardio & Strength are the most preferred workouts

Peak check-in time: 10 AM – 12 PM & 5 PM – 8 PM

Trainer Priya handled the highest number of members

Patia branch has slightly younger members compared to KIIT Road

Members aged 25–35 burn the most calories on average

📈 3. Business Insights

The gym should increase staff during peak hours.

More Cardio & Strength equipment needed based on usage.

Yearly package has the highest retention value → promote it.

Trainer-specific performance patterns help in allocating workloads.

Introduce targeted offers for age groups with low participation.

🤖 4. Machine Learning Models
A. Calories Burn Prediction (Regression)

Model: Linear Regression

Input Features: Age, Workout Type, Trainer, Branch

Output: Calories burned

Performance:

MAE ≈ 30 calories

Predicts calories for new members based on their profile.

B. Membership Type Classification (Classification)

Model: Random Forest Classifier

Input Features: Age, Gender, Calories, Workout Type, Trainer

Output: Monthly / Quarterly / Yearly

Performance:

Accuracy ≈ 80%

Useful for suggesting optimal membership plans.

📁 5. Folder Structure
Gym-Data-Analytics-Project
│── README.md
│── requirements.txt
│
├── dataset
│     └── Gym_Dataset_60Days.csv
│
├── notebooks
│     └── analysis.ipynb
│
├── scripts
│     ├── model_calories.py
│     └── model_membership.py
│
└── visuals
      ├── membership_distribution.png
      ├── workout_preference.png
      ├── trainer_performance.png
      ├── calories_distribution.png
      └── daily_trend.png
🛠️ 6. Tech Stack
Languages & Tools

Python

Pandas

NumPy

Matplotlib / Seaborn

Scikit-Learn

Excel & Pivot Tables

GitHub

Jupyter Notebook

🚀 7. How to Run This Project
Install Requirements
pip install -r requirements.txt
Run Notebook
jupyter notebook notebooks/analysis.ipynb
Run Machine Learning Scripts
python scripts/model_calories.py
python scripts/model_membership.py
📝 8. Conclusion

This project simulates a realistic data analyst workflow with:

✔ Data collection
✔ Cleaning
✔ Visualization
✔ Business problem solving
✔ Predictive modeling
✔ Documentation

It demonstrates analytical thinking, Python skills, and the ability to convert data into actionable insights.

⭐ 9. Author

Rahul Mishra
Data Analyst & Frontend Developer
📧 rahul.218840@gmail.com

📍 KIIT University