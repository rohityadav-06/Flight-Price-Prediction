# ✈️ Flight Price Prediction

A machine learning project to predict flight ticket prices based on various features such as journey date, departure time, arrival time, duration, and other categorical details.  
The project compares multiple regression models and selects the best one based on performance metrics.

---

## 📌 Overview

The aim of this project is to build a predictive model that estimates flight prices given flight details.  
The dataset is cleaned, preprocessed, and transformed before training multiple regression models.  
The best-performing model is selected based on **R² Score**.

---

## 📂 Dataset

- **File:** `Data_Train.xlsx`  
- **Source:** Provided dataset containing details of various flights, including:
  - Date of Journey
  - Departure Time
  - Arrival Time
  - Duration
  - Airline
  - Source and Destination
  - Number of Stops
  - Price (Target Variable)

---

## 🛠️ Technologies Used

- **Python 3**
- **Libraries:**
  - Pandas
  - NumPy
  - Scikit-learn
  - Matplotlib
  - Seaborn

---

## ⚙️ Data Preprocessing

- Converted date/time columns to proper datetime format
- Extracted **day** and **month** from journey date
- Extracted **hours** and **minutes** from departure and arrival times
- Converted duration into hours and minutes
- Encoded categorical variables using **Label Encoding**
- Handled missing values by removing null rows

---

## 🚀 Model Training & Evaluation

### Models Compared:
- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

### Evaluation Metrics:
- **R² Score**
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)

The model with the **highest R² score** is chosen as the best.

---

## 📊 Results

- **Best Model:** Random Forest Regressor (based on R² score)
- Example R² score: `0.91` (may vary depending on train/test split)

---

## 📂 Project Structure

```
📦 Flight-Price-Prediction
 ┣ 📜 Data_Train.xlsx        # Dataset
 ┣ 📜 flight_price_prediction.py  # Main code
 ┣ 📜 README.md              # Project documentation
 ┗ 📜 Submission.xlsx        #Submission file
```

---


## ✍️ Author

**Rohit Yadav**  
📧 Email: rohityadavofficial.06@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/rohit-yadav-datascientist/) | [GitHub](https://github.com/rohityadav-06)
