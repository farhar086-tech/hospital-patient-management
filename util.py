def validate_dataset(df):

    print("Checking dataset...")

    if df.empty:
        print("Dataset is empty!")
        return False

    if df.isnull().sum().sum() > 0:
        print("Missing values found!")
        return False

    if df["Patient_ID"].duplicated().any():
        print("Duplicate patient IDs found!")
        return False

    print("Dataset validation successful!")
    return True


def show_dataset_info(df):

    print("\nDataset Information")

    print("Total Records:", len(df))
    print("Total Columns:", len(df.columns))

    print("\nColumn Names:")
    print(list(df.columns))

    print("\nFirst Five Records:")
    print(df.head())
