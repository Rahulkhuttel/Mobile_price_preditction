# Used Phone Price Estimator

A simple web application built with **Python**, **Flask**, and **Scikit-learn** that estimates the resale value of a used smartphone based on its specifications and physical condition.

🔗 **Live Demo:**  [https://mobile-price-preditction-1-sn5i.onrender.com/]
*(Note: Hosted on Render's free tier, so it may take 30–50 seconds to wake up on the first visit.)*

---

## Features
- **Instant Price Estimation:** Predicts resale value based on brand, age (in months), RAM, storage, physical condition, and whether the original box and bill are included.
- **Clean Web Interface:** Built using HTML/CSS templates served through Flask.
- **Trained ML Model:** Uses a pre-trained Scikit-learn model (`price.joblib`) for fast predictions.

---

## Project Structure
- `app.py` — Main Flask application and routes
- `export_model.py` — Script used to train and export the machine learning model
- `price.joblib` — Saved trained model file
- `old_phone_price.csv` — Dataset used for training
- `templates/` & `static/` — Frontend HTML and styling files
- `requirements.txt` — Python dependencies for deployment

---

## Run Locally

If you want to run this project on your own computer:

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Mobile_price_preditction
   ```

2. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask server:**
   ```bash
   python app.py
   ```
   Then open `http://127.0.0.1:5000` in your browser.

---

## Future Improvements
- Add specific phone model names for more accurate pricing
- Include more brands and battery health options
