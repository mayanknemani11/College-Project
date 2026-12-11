from pathlib import Path
import pandas as pd 
import numpy as np


Repo_dir = Path(__file__).resolve().parent.parent
processed_dir = Repo_dir/"data"/"processed_data"/"Final_Output"
processed_dir.mkdir(parents=True, exist_ok=True)

'''
cleaned_df = pd.read_parquet(processed_dir/"cleaned_data.parquet")
medical_df = pd.read_parquet(processed_dir/"medical_data.parquet")
patient_df = pd.read_parquet(processed_dir/"patient_data.parquet")
billing_df = pd.read_parque(processed_dir/"billing_data.parquet")
'''

# 1. Financial & Revenue Cycle Management -

'''
Business Requirement - 

1.1. Identify High-Cost Medical Conditions: 
	Determine which medical conditions (Cancer, Diabetes, Obesity, etc.) generate the highest
	total and average Billing Amount to guide resource allocation and budgeting.

	The core business requirement to consider are:
		- Identifying which clinical pathways drive the highest financial burden
		- Distinguishing between high-volume routine costs and high-cost outlier treatments
		- Spotting revenue leakage (billed vs. realized earnings)
'''
def High_Cost_against_Condition(df: pd.DataFrame) -> pd.DataFrame:	
	df_group = df.groupby(["Medical Condition"],as_index = False).agg(
							Count_of_Patients = ("Billing Amount", "count"),
							Total_Billed = ("Billing Amount", "sum"),
							Total_Earning = ("Billing Amount",lambda x:x[x>0].sum()),
							Total_Due = ("Billing Amount",lambda x:x[x<0].sum()),
							Avg_Cost = ("Billing Amount","mean"),
							Median_Cost = ("Billing Amount", "median")
							)
	
	currency_cols = ["Total_Billed", "Total_Earning", "Total_Due", "Avg_Cost", "Median_Cost"]
	df_group[currency_cols] = df_group[currency_cols].round(2)

	return df_group.sort_values(by="Total_Billed", ascending=False)

'''
1.2 Evaluate Insurance Provider Reimbursement: 
	Compare average billing amounts and patient volumes across 
	Insurance Providers (Aetna, Blue Cross, Cigna, Medicare, UnitedHealthcare) 
	to identify contract negotiation opportunities.

	The core business requirement to consider are:
	    - Spotting Revenue Leakage (billed vs realized earnings)
'''
def Insurance_Provider_Reimbursement(df: pd.DataFrame) -> pd.DataFrame:
	df_group = df.groupby(["Insurance Provider"],as_index = False).agg(
							Count_of_Patients = ("Billing Amount", "count"),
							Avg_Cost = ("Billing Amount","mean"),
                            Total_Billed = ("Billing Amount", "sum")
							).assign(
								Patient_Volume =lambda x: np.round(
									((x["Count_of_Patients"]/x["Count_of_Patients"].sum())*100),2
                                )
                            )

	df_group = df_group.sort_values(by="Patient_Volume", ascending=False).reset_index(drop=True)

	# The line below ONLY provides a string formatting with '%' in the final csv:
	df_group["Patient_Volume"] = df_group["Patient_Volume"].map("{:.2f}%".format)

	currency_cols = ["Total_Billed", "Avg_Cost"]
	df_group[currency_cols] = df_group[currency_cols].round(2)
    # Sort while Patient_Volume is still numeric
	return df_group 


# Business Requirements 2 = Hospital Operations & Bed Capacity Planning
'''
2.1 Optimize Length of Stay (LOS): 
	Calculate the average duration between 
	Date of Admission and Discharge Date across different
	Medical Conditions and Admission Types (Emergency, Urgent, Elective) 
	to improve bed turnover and reduce bottlenecks.
'''
def Length_of_stay_Optimization(df: pd.DataFrame) -> pd.DataFrame:
	df["Length_of_Stay"] = (df["Date of Discharge"] - df["Date of Admission"]).dt.days.astype("Int64")
	df_group = df.groupby(["Medical Condition","Admission Type"],as_index = False).agg(
							Count_of_Patients = ("Billing Amount", "count"),
							Avg_Stay_Duration = ("Length_of_Stay","mean"),
             				Total_Stay_Duration = ("Length_of_Stay", "sum")
							)
	df_group["Avg_Stay_Duration"] = df_group["Avg_Stay_Duration"].round().astype("Int64") 
	df_group = df_group.sort_values(by="Avg_Stay_Duration", ascending=False).reset_index(drop=True)
	return df_group 

'''
2.2 Forecast Seasonal Admission Trends:
	Analyze Date of Admission over time (by month, quarter, and year)
	to predict peak hospital demand and schedule clinical staff accordingly.
'''


'''
3. Clinical Care & Resource Allocation -

    3.1 Track Medication & Treatment Patterns:
        Cross-reference Medical Condition with prescribed 
		Medication (Paracetamol, Ibuprofen, Lipitor, Penicillin, Aspirin) 
		to manage pharmacy inventory and verify treatment consistency.
'''
def Tracking_medication_treatment(df: pd.DataFrame) -> pd.DataFrame:
	df_group = df.groupby(["Medical Condition","Medication"],as_index = False).agg(
								Count_of_Patients = ("Billing Amount", "count"),
								Total_Billed = ("Billing Amount", "sum"),
								Avg_Cost = ("Billing Amount","mean"),		
								)
		
	currency_cols = ["Total_Billed","Avg_Cost"]
	df_group[currency_cols] = df_group[currency_cols].round(2)
	
	condtional_group = df_group.groupby("Medication")["Count of Patients"].transform("sum")
	df_group["Patient Volume"] = ((df_group["Count_of_Patient"]/condtional_group)*100).round(2)
	return df_group.sort_values(by="Patient Volume",ascending=False)

'''
    3.2 Evaluate Diagnostic Outcomes:
        Assess the distribution of Test Results (Normal, Abnormal, Inconclusive)
		by condition and admission type to identify areas where
		diagnostic accuracy or follow-up protocols need improvement.
'''

'''
4. Patient Demographics -

    4.1 Track Repeat Visits:
        Standardize patient Name formatting (fixing mixed capitalization) alongside demographics to identify readmission rates for chronic conditions like Diabetes and Hypertension.
'''



def main_output(df: pd.DataFrame) -> pd.DataFrame:
	
# Business Requirement 1.1 - Diagnostic Analysis (Cost against Medical Condition)''' 
	cost_vs_medication = High_Cost_against_Condition(df)

# Business Requirement 1.2 - 
	ins_pvd_reimbursement = Insurance_Provider_Reimbursement(df)
# Business Requirement 2.1 - 
	stay_duration = Length_of_stay_Optimization(df)
# Business Requirement 2.2 - Predictive Analysis
	
# Business Requirement 3.1 - 
	
# Business Requirement 3.2 - 
	


	Final_output = {
			"BR_1_1_cost_v_medical_condition": cost_vs_medication,
			"BR_1_2_ins_pvd_reimbursement": ins_pvd_reimbursement, 
			"BR_2_1_optimizing_stay_duration": stay_duration 
			#"BR_2_2_": 
			#"BR_3_1_:   
			#"BR_3_2_":
			#"Additional_analysis":
			}

	for filename, df_out in Final_output.items():
		df_out.to_csv(processed_dir/f"{filename}.csv", index = False)

