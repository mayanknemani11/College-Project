from pathlib import Path
import pandas as pd 
import numpy as np


Repo_dir = Path(__file__).resolve().parent.parent
processed_dir = Repo_dir/"data"/"processed_data"/"Final_Output"
processed_dir.mkdir(parents=True, exist_ok=True)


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
									((x["Count_of_Patients"]/x["Count_of_Patients"].sum())*100),4
                                )
                            )

	df_group = df_group.sort_values(by="Patient_Volume", ascending=False).reset_index(drop=True)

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
	df_new = df.copy()
	df_new["Length_of_Stay"] = (df_new["Date of Discharge"] - df_new["Date of Admission"]).dt.days.astype("Int64")
	df_group = df_new.groupby(["Medical Condition","Admission Type"],as_index = False).agg(
							Count_of_Patients = ("Billing Amount", "count"),
							Avg_Stay_Duration = ("Length_of_Stay","mean"),
             				Total_Stay_Duration = ("Length_of_Stay", "sum")
							)
	df_group["Avg_Stay_Duration"] = df_group["Avg_Stay_Duration"].round().astype("Int64") 
	df_group = df_group.sort_values(by=["Medical Condition","Avg_Stay_Duration"], ascending=False).reset_index(drop=True)
	return df_group 

'''
2.2 Historical Seasonal Admission Trends:
	Analyze Date of Admission over time (by month, quarter, and year)
	to predict peak hospital demand and schedule clinical staff accordingly.
'''
def seasonal_admission_trend(df: pd.DataFrame) -> pd.DataFrame:
	df_new= df.copy()

	#Setting Admission Dates as Index and sorting them 
	df_new = df_new.set_index("Date of Admission").sort_index()

	#Using the resample function to group each month 
	df_new_ME = df_new.resample("ME").size().rename('Monthly Admission').to_frame()

	#Pre-calculating trend
	#Baseline Avg.: for 12 Months Period
	df_new_ME["Rolling_12M_Avg"] = df_new_ME['Monthly Admission'].rolling(window=12, min_periods=1).mean().round().fillna(pd.NA)

	#Monthly Growth Pct: in %
	df_new_ME["Monthly_Growth_Pct"] = (((df_new_ME['Monthly Admission'] - df_new_ME["Rolling_12M_Avg"])/df_new_ME["Rolling_12M_Avg"])*100).round(2).fillna(pd.NA)

	#YoY Growth - By checking Avg.in Numbers
	df_new_ME["Prior_Year_Adms"] = df_new_ME["Rolling_12M_Avg"].shift(12).fillna(pd.NA)
	#Long Term Growth Percentage: Per 12 Months in %
	df_new_ME["Pct_YoY"] = (((df_new_ME["Rolling_12M_Avg"] - df_new_ME["Prior_Year_Adms"])/df_new_ME["Prior_Year_Adms"])*100).round(2).fillna(pd.NA)

	#Long Term Growth Percentage: Per Month
	df_new_ME["YoY_Growth"] = (df_new_ME["Monthly Admission"].pct_change(periods=12)).round(2).fillna(pd.NA)
	
	#Reseting index and adding clean columns for Power BI slicers
	df_new_ME["Yearly-Quarter"] = df_new_ME.index.to_period("Q").astype(str)
	df_new_ME["Year"] = df_new_ME.index.to_period("Y").astype(str)
	df_new_ME["Month"] = df_new_ME.index.to_period("M").astype(str)

	df_new_ME = df_new_ME.reset_index()
	return df_new_ME

'''
3. Clinical Care & Resource Allocation -

    3.1 Track Medication & Treatment Patterns:
        Cross-reference Medical Condition with prescribed Medication 
		(Paracetamol, Ibuprofen, Lipitor, Penicillin, Aspirin) 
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
	
	condtional_group = df_group.groupby("Medical Condition")["Count_of_Patients"].transform("sum")
	df_group["Patient Volume"] = ((df_group["Count_of_Patients"]/condtional_group)*100).round(2)
	return df_group.sort_values(by=["Medical Condition","Patient Volume"],ascending=False)

'''
    3.2 Evaluate Diagnostic Outcomes:
        Assess the distribution of Test Resultss (Normal, Abnormal, Inconclusive)
		by condition and admission type to identify areas where
		diagnostic accuracy or follow-up protocols need improvement.
'''
def Diagnostic_eval(df: pd.DataFrame) -> pd.DataFrame:
	df_group = df.groupby(["Test Results","Medical Condition","Admission Type"],as_index = False).agg(
								Count_of_Patients = ("Billing Amount", "count")		
								)
	
	condtional_group = df_group.groupby(["Medical Condition","Admission Type"])["Count_of_Patients"].transform("sum")
	df_group["Test_result_share_pct"] = ((df_group["Count_of_Patients"]/condtional_group)*100).round(2)

	df_pivoted = df_group.pivot(
		index = ["Medical Condition","Admission Type"],
		columns="Test Results",
		values="Test_result_share_pct"
	).reset_index()
	df_pivoted.columns.name = None
	df_pivoted.index = df_pivoted.index+1
	return df_pivoted

'''
4. Patient Demographics -

    4.1 Track Repeat Visits:
        Standardize patient Name formatting (fixing mixed capitalization) 
		alongside demographics to identify readmission rates
		for chronic conditions like Diabetes and Hypertension.
'''
def add_visiting_gap(df: pd.DataFrame) -> pd.DataFrame:
	df_sorted = df.sort_values(by=["Name","Gender","Blood Type","Date of Admission"]).copy()
	prev_discharge = df_sorted.groupby(["Name","Gender","Blood Type"])["Date of Discharge"].shift(1)
	df_sorted["Days_since_last_Discharge"] = (df_sorted["Date of Admission"] - prev_discharge).dt.days.clip(lower=0)
	return df_sorted

def readmission_rate_func(df_group: pd.DataFrame) -> pd.DataFrame:
	df_new = df_group.copy()
	df_readmission_rate = df_new.groupby(["Name", "Gender","Blood Type"], as_index=False).agg(
		Age = ("Age","max"),
		Total_Visits=("Date of Admission", "count"),
		First_Visit=("Date of Admission", "min"),
		Last_Visit=("Date of Admission", "max"),
		Avg_Visiting_Gap=("Days_since_last_Discharge", "mean"),
		Total_Billing=("Billing Amount", "sum")
	).query("Total_Visits > 1").sort_values(by="Total_Visits", ascending=False, ignore_index=True)
	df_readmission_rate["Avg_Visiting_Gap"] = df_readmission_rate["Avg_Visiting_Gap"].round()
	df_readmission_rate["Total_Billing"] = df_readmission_rate["Total_Billing"].round()
	return df_readmission_rate


def readmission_to_condition(df_group: pd.DataFrame) -> pd.DataFrame:
	#df_group = df.sort_values(by=["Name", "Date of Admission"]).copy()
	df_new = df_group.copy()
	df_new["Readmission_under_30days"] = df_new["Days_since_last_Discharge"].between(0,30,inclusive="both")
	df_readmission_on_medical_connec = df_new.groupby("Medical Condition", as_index = False).agg(
		Total_patients=("Name", "count"),
		Readmission_under30days=("Readmission_under_30days", "sum")
	).assign(
		Readmission_pct=lambda x: (
			(x["Readmission_under30days"] / x["Total_patients"]) * 100
		)
	).sort_values(by="Readmission_pct", ascending=False, ignore_index=True)
	
	df_readmission_on_medical_connec["Readmission_pct"] = (
		df_readmission_on_medical_connec["Readmission_pct"].round(2)
	)
	return df_readmission_on_medical_connec

# Main function to get the output
def main_output(df: pd.DataFrame) -> None:
	
# Business Requirement 1.1 - Diagnostic Analysis (Cost against Medical Condition)''' 
	cost_vs_medication = High_Cost_against_Condition(df)

# Business Requirement 1.2 - 
	ins_pvd_reimbursement = Insurance_Provider_Reimbursement(df)
# Business Requirement 2.1 - 
	stay_duration = Length_of_stay_Optimization(df)
# Business Requirement 2.2 - Predictive Analysis
	admission_trend = seasonal_admission_trend(df)
# Business Requirement 3.1 - 
	medication_against_treatment = Tracking_medication_treatment(df)
# Business Requirement 3.2 - 
	Diagnostic_eval_var = Diagnostic_eval(df)
# Business Requirement 4.1 - 
	new_df = add_visiting_gap(df)
	readmission_rate = readmission_rate_func(new_df)
	readmission_on_medical_connec = readmission_to_condition(new_df)



	Final_output = {
			"BR_1_1_cost_v_medical_condition": cost_vs_medication,
			"BR_1_2_ins_pvd_reimbursement": ins_pvd_reimbursement, 
			"BR_2_1_optimizing_stay_duration": stay_duration,
			"BR_2_2_admission_trend": admission_trend,
			"BR_3_1_medication_against_treatment": medication_against_treatment,
			"BR_3_2_Diagnostic_eval": Diagnostic_eval_var,
			"BR_4_readmission_rate": readmission_rate,
			"BR_4_readmission_against_condition": readmission_on_medical_connec
			}

	for filename, df_out in Final_output.items():
		df_out.to_csv(processed_dir/f"{filename}.csv", index = False)
