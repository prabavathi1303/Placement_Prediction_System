# Student Placement Prediction System

## Project Overview

The Student Placement Prediction System is a machine learning-based web application developed using Django and Python. It predicts whether a student is likely to get placed based on academic performance, technical skills, internships, projects, and other relevant factors.

The system also provides student performance analysis and personalized recommendations to help students improve their placement opportunities.

## Features

- Student placement prediction using Machine Learning.
- Random Forest Classification algorithm.
- Student academic details input.
- Placement status prediction (Placed / NotPlaced).
- Student performance analysis with graphical representation.
- Personalized recommendations for skill improvement.
- User-friendly and responsive interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Web application framework |
| HTML | Web page structure |
| CSS | Styling |
| Bootstrap | Responsive user interface |
| JavaScript | Frontend functionality |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Joblib | Saving and loading the trained model |

## Machine Learning Algorithm

**Random Forest Classifier**

The Random Forest algorithm is used to predict student placement status based on the available student details.

The model is trained using a placement dataset and saved using Joblib for integration with the Django application.

## Input Features

- CGPA
- Number of Internships
- Number of Projects
- Workshops and Certifications
- Aptitude Test Score
- Soft Skills Rating
- Extracurricular Activities
- Placement Training
- SSC Marks
- HSC Marks

## Project Structure

```text
Placement_Prediction/
│
├── config/
├── dataset/
│   └── placement_data.csv
│
├── predictor/
│   ├── templates/
│   ├── static/
│   ├── model.pkl
│   ├── label_encoder.pkl
│   ├── views.py
│   └── urls.py
│
├── generate_analysis.py
├── train_model.py
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/prabavathi1303/Placement_Prediction_System.git
```

### 2. Navigate to the Project Folder

```bash
cd Placement_Prediction_System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Run the Django Server

```bash
python manage.py runserver
```

### 8. Open the Application

Visit:

```text
http://127.0.0.1:8000/
```

## Project Workflow

1. Enter student academic and personal development details.
2. Submit the student information.
3. The Random Forest model predicts placement status.
4. The Analysis page displays the prediction and performance graph.
5. The Recommendation page provides suggestions for improvement.

## Project Outcome

The application provides an estimated placement prediction based on student information. It also helps students identify areas for improvement through personalized recommendations.

**Note:** Predictions are estimates based on the training dataset and are not guarantees of actual placement outcomes.
