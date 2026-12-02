
# Student Performance Predictor (EDA + ML + FastAPI)

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML%20Pipeline-F7931E)
![FastAPI](https://img.shields.io/badge/FastAPI-REST%20API-009688)

## Project Overview

An end-to-end data science and machine learning project that analyzes student exam performance and serves real-time multi-output score predictions via a **FastAPI** backend.

Using demographic and academic background attributes, the model simultaneously predicts three target scores:
- **Math Score**
- **Reading Score**
- **Writing Score**

---

## Repository Structure

```text
Student-Performace-Predictor/
├── StudentsPerformance.csv              # Raw dataset containing student attributes and exam scores
├── Student_Performance_EDA.ipynb        # Exploratory Data Analysis (distributions, correlations, visual insights)
├── Student_Performance_Predictor.ipynb  # Preprocessing pipeline, multi-output Linear Regression training & evaluation
├── student_model.joblib                 # Serialized Scikit-learn Pipeline (ColumnTransformer + LinearRegression)
├── main.py                              # FastAPI application with Pydantic schema validation
├── requirements.txt                     # Pinned Python dependencies
├── .gitignore                           # Excludes local virtual environments and cache files
└── README.md                            # Project documentation
```

---

## Machine Learning Pipeline

1. **Preprocessing (`ColumnTransformer`):**
   - Encodes categorical variables (`gender`, `race/ethnicity`, `parental level of education`, `lunch`, `test preparation course`) cleanly without data leakage.
2. **Model (`LinearRegression`):**
   - Multi-output regression model trained to predict `math score`, `reading score`, and `writing score` in a single forward pass.
3. **Serialization (`joblib`):**
   - Both preprocessing and estimator steps are bundled inside a single Scikit-learn `Pipeline` (`student_model.joblib`) so inference matches training transformations automatically.

---

## Setup & Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/GauravPrabhu234/Student-Performace-Predictor.git
cd Student-Performace-Predictor
```

### 2. Create and Activate a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Server
```bash
uvicorn main:app --reload
```
Once running, open the interactive Swagger UI documentation in your browser at:
`http://127.0.0.1:8000/docs`

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Root welcome message confirming the API is active |
| `GET` | `/health` | Health check confirming server and loaded model status |
| `POST` | `/predict` | Accepts student background attributes and returns predicted exam scores |

### Sample Request (`POST /predict`)
```json
{
  "gender": "female",
  "race_ethnicity": "group C",
  "parental_level_of_education": "bachelor's degree",
  "lunch": "standard",
  "test_preparation_course": "completed"
}
```

### Sample Response
```json
{
  "math_score": 69.25,
  "reading_score": 78.40,
  "writing_score": 79.15
}
```
