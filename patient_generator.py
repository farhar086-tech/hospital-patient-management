import pandas as pd
import numpy as np
import random
from faker import Faker
from datetime import timedelta

fake = Faker()

def generate_patients(number=500):

    diseases = [
        "Diabetes",
        "Hypertension",
        "Asthma",
        "Heart Disease",
        "Gastritis",
        "Typhoid",
        "Viral Fever"
    ]

    departments = [
        "Cardiology",
        "General Medicine",
        "Neurology",
        "Orthopedics",
        "Dermatology"
    ]

    doctors = [
        "Dr. Sharma",
        "Dr. Khan",
        "Dr. Reddy",
        "Dr. Patel",
        "Dr. Ahmed"
    ]

    rooms = ["General", "Semi-Private", "Private"]

    blood_groups = [
        "A+", "A-", "B+", "B-",
        "O+", "O-", "AB+", "AB-"
    ]

    insurance = [
        "Star Health",
        "HDFC Ergo",
        "ICICI Lombard",
        "None"
    ]

    records = []

    for i in range(number):

        age = random.randint(1, 90)
        height = round(random.uniform(140, 190), 1)
        weight = round(random.uniform(40, 100), 1)

        bmi = round(weight / ((height / 100) ** 2), 2)

        admission = fake.date_between(
            start_date="-2y",
            end_date="today"
        )

        stay = random.randint(1, 15)
        discharge = admission + timedelta(days=stay)

        room = random.choice(rooms)

        room_charge = {
            "General": 1000,
            "Semi-Private": 2500,
            "Private": 5000
        }[room]

        treatment = random.randint(3000, 50000)
        medication = random.randint(500, 10000)

        records.append({
            "Patient_ID": f"P{i+1:04d}",
            "Patient_Name": fake.name(),
            "Age": age,
            "Gender": random.choice(["Male", "Female"]),
            "Blood_Group": random.choice(blood_groups),
            "City": fake.city(),
            "State": fake.state(),
            "Height_cm": height,
            "Weight_kg": weight,
            "BMI": bmi,
            "Disease": random.choice(diseases),
            "Department": random.choice(departments),
            "Doctor_Name": random.choice(doctors),
            "Admission_Date": admission,
            "Discharge_Date": discharge,
            "Length_of_Stay_Days": stay,
            "Room_Type": room,
            "Room_Charge_Per_Day": room_charge,
            "Treatment_Cost": treatment,
            "Medication_Cost": medication,
            "Insurance_Provider": random.choice(insurance),
            "Insurance_Coverage_Percent": random.choice([0, 50, 75, 100]),
            "Payment_Status": random.choice(
                ["Paid", "Pending", "Partially Paid"]
            ),
            "Patient_Outcome": random.choice(
                ["Recovered", "Under Treatment", "Referred"]
            ),
            "Emergency_Admission": random.choice(["Yes", "No"]),
            "Visit_Type": random.choice(["Emergency", "Regular"]),
            "Marital_Status": random.choice(
                ["Single", "Married", "Other"]
            ),
            "Smoking_Status": random.choice(
                ["Smoker", "Non-Smoker"]
            ),
            "Allergy_Status": random.choice(
                ["Yes", "No"]
            )
        })

    return pd.DataFrame(records)
