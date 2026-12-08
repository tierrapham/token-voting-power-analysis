import pandas as pd

# Each row represents a voting record
# Column 1: Owner
# Coulmn 2: Choices
# Column 3: Vote Power
# Column 4: Percentage
# Column 5: Proxy Name
# Column 6: Voted Via

def top_n_voting_power (df, top_n):
    df["Vote Power"] = df["Vote Power"].str.replace(',', '') # Replaces the ',' characters in the 'Vote Power' data column with white space (removes them) to allow the data to be converted to numbers and evaluated

    df["Vote Power"] = pd.to_numeric(df["Vote Power"], errors="coerce") # Converts the data in the 'Vote Power' column into numeric values

    total_vote_power = df["Vote Power"].sum() # Sums the voting power of all owners/voting records
    top_n_df = df.nlargest(top_n, "Vote Power") # Sorts the data from largest to smallest by the 'Vote Power'
    top_n_vote_power = top_n_df["Vote Power"].sum() # Sums the voting power of the top N wallets (chosen by the user)

    top_percent = (top_n_vote_power/total_vote_power)*100 #Determines the total percentage of voting power that belongs to the top N wallets (there is also a 'Percentage' column that is very helpful in simply expressing the percentage of total voting power belonging to each voting record. However, after comparing the two methods (using the sum of the 'Percentage' column; and manually calculating the percentage by summing the top N wallets voting power, the total overall voting power, and dividing the two) it was observed that the two values were not always exact equivalents. It seems that the 'Percentage' column may be filled with pre-rounded decimals causing slight value differences. Therefore, to ensure the most accurate values and findings, the manual calculation method was chosen)

    return df, top_n_df, top_percent

def hip_dashboard_metrics(hip_df):
    hip_total = len(hip_df['HIP #'])
    
    passed_hips = (hip_df['Outcome'].str.strip().str.lower() == 'pass').sum()
    
    rejected_hips = (hip_df['Outcome'].str.strip().str.lower() == 'fail').sum()
    
    withdrawn_hips = (hip_df['Outcome'].str.strip().str.lower() == 'withdrawn').sum()
    
    approval_rate = passed_hips / (rejected_hips + withdrawn_hips)
    
    rejection_rate = rejected_hips / (passed_hips + withdrawn_hips)
    
    withdrawal_rate = withdrawn_hips / (passed_hips + rejected_hips)
    
    met_quorum_hips = (hip_df['Quorum met?'].str.strip().str.lower() == 'y').sum()
    
    not_met_quorum_hips = (hip_df['Quorum met?'].str.strip().str.lower() == 'n').sum()
    
    quorum_success_rate = met_quorum_hips / not_met_quorum_hips
    
    hip_df['Vote margin (% yes)'] = (hip_df['Vote margin (% yes)'].str.replace('%', ''))
    
    avg_vote_margin = pd.to_numeric(hip_df['Vote margin (% yes)']).mean()
    
    median_vote_margin = pd.to_numeric(hip_df['Vote margin (% yes)']).median()
    
    total_vehnt_cast = pd.to_numeric(hip_df['Total veHNT cast']).sum()
    
    avg_vehnt_cast = pd.to_numeric(hip_df['Total veHNT cast']).mean()
    
    #passed_categories = (hip_df[hip_df['Outcome'].str.strip().str.lower() == 'passed'].groupby('Topic category').size().sort_values(ascending=False)) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html and https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.size.html and https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
    
    #top_passed_category = passed_categories.idxmax() # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.idxmax.html
    
    return hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, met_quorum_hips, not_met_quorum_hips, quorum_success_rate, avg_vote_margin, median_vote_margin, total_vehnt_cast, avg_vehnt_cast#, top_passed_category