import pandas as pd
def get_test_data():

    df = pd.read_excel(r"E:\Nishchal\CapstoneProject\TestData\Data.xlsx")
    df["Month"] = pd.to_datetime(df["Month"]).dt.strftime("%d %b")
    test_data = []

    for i,row in df.iterrows():

        test_data.append(
            (
                row["Departure_City"],
                row["Arival_City"],
                row["Flight_Type"],
                row["Title"],
                row["First_Name"],
                row["Last_Name"],
                row["Email"],
                row["Country_Code"],
                str(row["Phone"]),
                row["Nationality"],
                str(row["Day"]),
                row["Month"],
                str(row["Year"]),
                str(row["ID_Number"])
            )
        )

    return test_data