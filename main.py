from patient_generator import generate_patients
from utils import validate_dataset, show_dataset_info

def main():

    print("HOSPITAL PATIENT MANAGEMENT")
    print("---------------------------")

    df = generate_patients(500)

    if validate_dataset(df):

        df.to_csv(
            "hospital_patients.csv",
            index=False
        )

        show_dataset_info(df)

        print("\nCSV file created successfully!")

if __name__ == "__main__":
    main()
