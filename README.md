# 🏠 House Price Prediction using Machine Learning

## 📌 Project Overview

This project is a Machine Learning web application that predicts the selling price of a house based on its features. The model is trained using the House Prices dataset and deployed using the Flask web framework.

Users can enter house details through a simple web interface and receive an estimated house price instantly.

---

## 🚀 Features

- Predicts house prices using Machine Learning
- Interactive and user-friendly web interface
- Flask backend for handling predictions
- Input validation for user inputs
- Clean and organized project structure
- Easy to run on any system

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML5
- CSS3
- Jupyter Notebook

---

## 🤖 Machine Learning Model

**Algorithm:** Linear Regression

**Why Linear Regression?**

Linear Regression was chosen because it is simple, fast, and suitable for predicting continuous numerical values such as house prices. It also provides a strong baseline model for regression problems.

**Evaluation Metric**

- Mean Absolute Error (MAE)

**Features Used**

- Overall Quality
- Ground Living Area
- Garage Capacity
- Garage Area
- Total Basement Area
- Number of Full Bathrooms
- Year Built

---

## 📂 Project Structure

```text
Houseprice/
│
├── data/
│   └── train.csv
│
├── images/
│
├── model/
│   └── house_price_model.pkl
│
├── notebooks/
│   └── analysis.ipynb
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Houseprice.git
```

### 2. Navigate to the project folder

```bash
cd Houseprice
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Run the Flask application

```bash
python app.py
```

### 7. Open your browser

```
http://127.0.0.1:5000
```

---

## 📷 Project Screenshots

### 🏠 Home Page

![Home Page](images/home_page.png)

### 📊 Prediction Result

![Prediction Result](images/prediction_result.png)

## 🎯 Future Improvements

- Improve prediction accuracy using advanced regression models such as Random Forest and XGBoost.
- Add more house features for prediction.
- Deploy the application using Render or Railway.
- Connect the application to a database.
- Build a REST API for predictions.
- Add user authentication.

---

## 📚 What I Learned

During this project, I learned:

- Data preprocessing using Pandas
- Training and evaluating a Machine Learning model
- Saving and loading models using Pickle
- Building a Flask web application
- Connecting HTML forms with a Machine Learning model
- Creating responsive web pages using HTML and CSS
- Managing Python dependencies using Virtual Environments
- Preparing projects for GitHub using `.gitignore` and `README.md`

---

## 👩‍💻 Author

**Swapna**

Bachelor of Engineering (B.E.) Student

Intrested in:

- Machine Learning
- Python
- Data Structures & Algorithms
- Software Development

---

## 📄 License

This project is created for learning and educational purposes.