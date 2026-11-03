# %% Import libraries
import pandas as pd

# %% Define the variable to store the path of the data files
path_patient = "../data/Patient.xlsx"
path_visit_part1 = "../data/Visit_part1.csv"
path_visit_part2 = "../data/Visit_part2.csv"
path_visit_part3 = "../data/Visit_part3.csv"
path_department = "../data/Department.csv"

path_output_merged_data = "../data/output_merged_data.xlsx"

# %% Read the data

print("Reading the data ...")

print("Reading the Patient data ...")
df_patient = pd.read_excel(path_patient)

print("Reading the Visit data ...")
df_visit_part1 = pd.read_csv(path_visit_part1)
df_visit_part2 = pd.read_csv(path_visit_part2)
df_visit_part3 = pd.read_csv(path_visit_part3)

print("Reading the Department data ...")
df_department = pd.read_csv(path_department)

# %% Concatenate the data

print("Concatenating the Visit data 3 files into 1 file ...")
lst_visit_parts = [df_visit_part1, df_visit_part2, df_visit_part3]
df_visit = pd.concat(lst_visit_parts, ignore_index=True)

# %% Merge the data

print("Merging the data ...")

print("Merging the Visit and Patient data ...")
df_merged = pd.merge(
    df_visit, df_patient, left_on="patient_id", right_on="patientID", how="inner"
)

print("Merging the merged data with the Department data ...")
df_visit_dept = pd.merge(
    df_merged,
    df_department,
    left_on="dept_code",
    right_on="Department_Code",
    how="inner",
)

# %% Export the data in Excel
print("Exporting the merged data to Excel ...")
df_visit_dept.to_excel(path_output_merged_data, index=False)

# %%
