from django.shortcuts import render, redirect
from django.conf import settings
from pathlib import Path
import joblib
import pandas as pd

# Load trained model and label encoder
MODEL_PATH = Path(__file__).resolve().parent / 'model.pkl'
ENCODER_PATH = Path(__file__).resolve().parent / 'label_encoder.pkl'

model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)


def home(request):
    return render(request, 'predictor/home.html')


def analysis(request):

    result = request.session.get('result', 'No prediction available')

    return render(request, 'predictor/analysis.html', {
        'result': result
    })



def prediction(request):

    if request.method == 'POST':

        # Get student details
        cgpa = float(request.POST.get('cgpa'))
        internships = int(request.POST.get('internships'))
        projects = int(request.POST.get('projects'))
        workshops = int(request.POST.get('workshops'))
        aptitude = float(request.POST.get('aptitude'))
        softskills = float(request.POST.get('softskills'))
        extracurricular = int(request.POST.get('extracurricular'))
        training = int(request.POST.get('training'))
        ssc = float(request.POST.get('ssc'))
        hsc = float(request.POST.get('hsc'))

        # Prepare student data
        student_data = pd.DataFrame([{
            'CGPA': cgpa,
            'Internships': internships,
            'Projects': projects,
            'Workshops/Certifications': workshops,
            'AptitudeTestScore': aptitude,
            'SoftSkillsRating': softskills,
            'ExtracurricularActivities': extracurricular,
            'PlacementTraining': training,
            'SSC_Marks': ssc,
            'HSC_Marks': hsc
        }])

        # Predict placement status
        prediction_value = model.predict(student_data)[0]
        result = encoder.inverse_transform([prediction_value])[0]

        # Generate recommendations
        recommendations = []

        if cgpa < 7:
            recommendations.append("Improve your CGPA through regular study and practice.")

        if internships == 0:
            recommendations.append("Try to complete an internship to gain practical experience.")

        if projects < 2:
            recommendations.append("Build more academic or real-world projects.")

        if workshops == 0:
            recommendations.append("Attend technical workshops and earn certifications.")

        if aptitude < 60:
            recommendations.append("Practice quantitative aptitude and logical reasoning.")

        if softskills < 3:
            recommendations.append("Improve communication, teamwork and presentation skills.")

        if extracurricular == 0:
            recommendations.append("Participate in extracurricular activities to develop teamwork.")

        if training == 0:
            recommendations.append("Attend placement training and mock interviews.")

        if ssc < 60 or hsc < 60:
            recommendations.append("Strengthen your academic fundamentals.")

        if not recommendations:
            recommendations.append("Excellent profile! Continue developing your technical and communication skills.")

        # Save results in session
        request.session['result'] = result
        request.session['recommendations'] = recommendations

        return redirect('analysis')

    return render(request, 'predictor/prediction.html')


def recommendation(request):

    result = request.session.get('result', 'No prediction available')

    recommendations = request.session.get('recommendations', [])

    return render(request, 'predictor/recommendation.html', {
        'result': result,
        'recommendations': recommendations
    })
