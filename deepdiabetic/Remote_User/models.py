from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)


class predict_diabetic_eye_diseases(models.Model):

    Fid= models.CharField(max_length=3000)
    PatientAge= models.CharField(max_length=3000)
    PatientSex= models.CharField(max_length=3000)
    Left_Diagnostic_Keywords= models.CharField(max_length=3000)
    RightDiagnostic_Keywords= models.CharField(max_length=3000)
    Glucose= models.CharField(max_length=3000)
    DiabetesPedigreeFunction= models.CharField(max_length=3000)
    BMI= models.CharField(max_length=3000)
    LATITUDE= models.CharField(max_length=3000)
    LONGITUDE= models.CharField(max_length=3000)
    Prediction= models.CharField(max_length=3000)

class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)



