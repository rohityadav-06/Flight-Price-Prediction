# Import important Libraries
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

import warnings
warnings.filterwarnings("ignore")

# import data
df = pd.read_excel("Data_Train.xlsx")

# information about data
print(df.head())
print(df.info())
print(df.describe())
print(df.shape)

# Check missing values
print(df.isnull().sum())

# Drop null values
df.dropna(inplace=True)

print(df.isnull().sum())

print(df.dtypes)

# Change date type data object to dateTime format
def change_into_datetime(col):
    df[col] = pd.to_datetime(df[col])

print(df.columns)

for i in["Date_of_Journey", "Dep_Time", "Arrival_Time"]:
    change_into_datetime(i)

print(df.dtypes)

# Extract Day, Month from Date_of_Journey
df['journey_day']=df['Date_of_Journey'].dt.day
df['journey_month']=df['Date_of_Journey'].dt.month
df.drop("Date_of_Journey", axis=1, inplace=True)
# print(df.head())

# Extract Hour and Minutes 

def extract_hour(data, col):
    data[col+"_hour"] = data[col].dt.hour

def extract_minute(data, col):
    data[col+"_minute"] = data[col].dt.minute

def drop_col(data, col):
    data.drop(col,axis=1, inplace=True)

extract_hour(df,'Dep_Time')
extract_minute(df,"Dep_Time")
drop_col(df,"Dep_Time")

extract_hour(df,'Arrival_Time')
extract_minute(df,"Arrival_Time")
drop_col(df,"Arrival_Time")
print(df.head())

# Convert duration into hour and minute
duration_hours = []
duration_mins = []

for d in df['Duration']:
    h, m = 0, 0
    if 'h' in d:
        h = int(d.split('h')[0])
    if 'm' in d:
        if 'h' in d:
            m = int(d.split('h')[1].replace('m', '').strip()) if d.split('h')[1].replace('m', '').strip() != '' else 0
        else:
            m = int(d.replace('m', '').strip())
    duration_hours.append(h)
    duration_mins.append(m)

df['Duration_hours'] = duration_hours
df['Duration_mins'] = duration_mins
df.drop("Duration", axis=1, inplace=True)

# print(df.dtypes)

# convert catogerical data into integer type
cat_cols = df.select_dtypes(include='object').columns
for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])

# Calculate correlation matrix
corr = df.corr()

# Plot heatmap
plt.figure(figsize=(12,8))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# Split data
X = df.drop('Price', axis=1)
y = df['Price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Models to compare-
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(random_state=42),
    "Gradient Boosting": GradientBoostingRegressor(random_state=42)
}

results = {}


# 5. Train and evaluate each model
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    r2 = r2_score(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_test, y_pred)
    
    results[name] = {
        "R2 Score": r2,
        "MSE": mse,
        "RMSE": rmse,
        "MAE": mae
    }

# Select best model
best_model_name = max(results, key=lambda k: results[k]["R2 Score"])
best_model_metrics = results[best_model_name]

# Print results
print(f"Best Model: {best_model_name}")
print("R2 Score:", best_model_metrics["R2 Score"])
print("MSE:", best_model_metrics["MSE"])
print("RMSE:", best_model_metrics["RMSE"])
print("MAE:", best_model_metrics["MAE"])

final_model = RandomForestRegressor(random_state=42)
final_model.fit(X_train,y_train)
final_predict = final_model.predict(X_test)
print(r2_score(y_test, final_predict))


# Save to Excel
submission_df = pd.DataFrame(final_predict, columns=["Price"])
submission_df.to_excel("submission.xlsx", index=False)