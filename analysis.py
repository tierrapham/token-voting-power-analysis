import pandas as pd

# Each row represents a voting record
# Column 1: Owner
# Coulmn 2: Choices
# Column 3: Vote Power
# Column 4: Percentage
# Column 5: Proxy Name
# Column 6: Voted Via


def top_n_voting_power (df, top_n):
    df = df.copy()
    df["Vote Power"] = df["Vote Power"].str.replace(',', '') # Replaces the ',' characters in the 'Vote Power' data column with white space (removes them) to allow the data to be converted to numbers and evaluated

    df["Vote Power"] = pd.to_numeric(df["Vote Power"], errors="coerce") # Converts the data in the 'Vote Power' column into numeric values

    total_vote_power = df["Vote Power"].sum() # Sums the voting power of all owners/voting records
    top_n_df = df.nlargest(top_n, "Vote Power") # Sorts the data from largest to smallest by the 'Vote Power'
    top_n_vote_power = top_n_df["Vote Power"].sum() # Sums the voting power of the top N wallets (chosen by the user)

    top_percent = (top_n_vote_power/total_vote_power)*100 #Determines the total percentage of voting power that belongs to the top N wallets (there is also a 'Percentage' column that is very helpful in simply expressing the percentage of total voting power belonging to each voting record. However, after comparing the two methods (using the sum of the 'Percentage' column; and manually calculating the percentage by summing the top N wallets voting power, the total overall voting power, and dividing the two) it was observed that the two values were not always exact equivalents. It seems that the 'Percentage' column may be filled with pre-rounded decimals causing slight value differences. Therefore, to ensure the most accurate values and findings, the manual calculation method was chosen)

    return top_n_df, top_percent

def hip_dashboard_metrics(hip_df):
    hip_total = len(hip_df['HIP #'])
    
    passed_hips = (hip_df['Outcome'].str.strip().str.lower() == 'pass').sum()
    
    rejected_hips = (hip_df['Outcome'].str.strip().str.lower() == 'fail').sum()
    
    withdrawn_hips = (hip_df['Outcome'].str.strip().str.lower() == 'withdrawn').sum()
    
    approval_rate = (passed_hips / hip_total) * 100
    
    rejection_rate = (rejected_hips / hip_total) * 100
    
    withdrawal_rate = (withdrawn_hips / hip_total) * 100
    
    met_quorum_hips = (hip_df['Quorum met?'].str.strip().str.lower() == 'y').sum()
    
    not_met_quorum_hips = (hip_df['Quorum met?'].str.strip().str.lower() == 'n').sum()
    
    quorum_success_rate = (met_quorum_hips / hip_total) * 100
    
    hip_df['Vote margin (% yes)'] = (hip_df['Vote margin (% yes)'].str.replace('%', ''))
    
    avg_vote_margin = pd.to_numeric(hip_df['Vote margin (% yes)']).mean()
    
    median_vote_margin = pd.to_numeric(hip_df['Vote margin (% yes)']).median()
    
    total_vehnt_cast = pd.to_numeric(hip_df['Total veHNT cast']).sum()
    
    avg_vehnt_cast = pd.to_numeric(hip_df['Total veHNT cast']).mean()
    
    return hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, met_quorum_hips, not_met_quorum_hips, quorum_success_rate, avg_vote_margin, median_vote_margin, total_vehnt_cast, avg_vehnt_cast

def voting_power_concentration(df):
    df = df.copy()
    df["Vote Power"] = pd.to_numeric(df["Vote Power"].astype(str).str.replace(',', '', regex=False), errors="coerce")
    
    total_vote_power = df["Vote Power"].sum()

    top_5_wallets = df.nlargest(5, "Vote Power")
    top_5_vote_power_sum = top_5_wallets["Vote Power"].sum()
    top_5 = (top_5_vote_power_sum / total_vote_power) * 100

    top_10_wallets = df.nlargest(10, "Vote Power")
    top_10_vote_power_sum = top_10_wallets["Vote Power"].sum()
    top_10 = (top_10_vote_power_sum / total_vote_power) * 100

    top_20_wallets = df.nlargest(20, "Vote Power")
    top_20_vote_power_sum = top_20_wallets["Vote Power"].sum()
    top_20 = (top_20_vote_power_sum / total_vote_power) * 100

    top_50_wallets = df.nlargest(50, "Vote Power")
    top_50_vote_power_sum = top_50_wallets["Vote Power"].sum()
    top_50 = (top_50_vote_power_sum / total_vote_power) * 100

    top_100_wallets = df.nlargest(100, "Vote Power")
    top_100_vote_power_sum = top_100_wallets["Vote Power"].sum()
    top_100 = (top_100_vote_power_sum / total_vote_power) * 100

    return top_5, top_10, top_20, top_50, top_100

def governance_by_topic_category (wallet_hip_data):
    passed_hips = wallet_hip_data.loc[wallet_hip_data['Outcome'].str.strip().str.lower() == 'pass', 'Topic category'].value_counts()
    print(passed_hips)

    rejected_hips = wallet_hip_data.loc[wallet_hip_data['Outcome'].str.strip().str.lower() == 'fail', 'Topic category'].value_counts()
    print(rejected_hips)

    categories = []
    for item in wallet_hip_data["Topic category"]:
        if item not in categories:
            categories.append(item)

    topic_categories = pd.DataFrame (index=categories, columns=['Passed', 'Rejected', 'Withdrawn']) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame

    for category in categories:
        topic_categories.loc[category, 'Passed'] = (passed_hips.get(category, 0)) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.get.html#pandas.DataFrame.get
        
        topic_categories.loc[category, 'Rejected'] = (rejected_hips.get(category, 0))

        topic_categories.loc[category, 'Withdrawn'] = 0
    print(topic_categories)
    return topic_categories

def nakamoto_coefficient(hip_file):
    hip_file = hip_file.copy()
    hip_file = hip_file.sort_values(by="Percentage", ascending=False) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html
    cumulative_percent = hip_file["Percentage"].cumsum()
    nakamoto = (cumulative_percent < 50).sum() + 1

    if nakamoto <= 1:
        interpretation = "There is extremely high voting power concentration. A single wallet controls at least 50% of voting power."
    elif nakamoto <= 3:
        interpretation = "There is very high voting power concentration. Three or fewer wallets control at least 50% of voting power."
    elif nakamoto <= 5:
        interpretation = "There is high voting power concentration."
    elif nakamoto <= 10:
        interpretation = "There is moderate voting power concentration."
    elif nakamoto <= 20:
        interpretation = "There is relatively low voting power concentration."
    else:
        interpretation = "There is low voting power concentration. A large number of wallets are needed to reach 50% of voting power."
    return nakamoto, interpretation

def gini_coefficient(hip_file):
    hip_file = hip_file.copy()
    hip_file["Vote Power"] = pd.to_numeric(hip_file["Vote Power"].astype(str).str.replace(',', '', regex=False), errors="coerce")
    
    hip_file = hip_file.sort_values(by="Vote Power", ascending=True)

    total_voting_weight = hip_file["Vote Power"].sum()
    n = len(hip_file["Vote Power"])

    total = 0
    for i in range (1, n + 1):
        total = total + (i * hip_file["Vote Power"].iloc[i - 1])

    gini = ((2 * total) / (n * total_voting_weight)) - ((n + 1) / n)
    
    if gini == 0:
        interpretation = "There is complete equality in voting power."
    elif gini <= 0.20:
        interpretation = "There is very low inequality in voting power."
    elif gini <= 0.40:
        interpretation = "There is relatively low inequality in voting power."
    elif gini <= 0.60:
        interpretation = "There is moderate inequality in voting power."
    elif gini <= 0.80:
        interpretation = "There is high inequality in voting power."
    else:
        interpretation = "There is very high inequality in voting power."
    return gini, interpretation

def get_comparison_hip_governance_metrics(hip_gov_data):
    vote_date = hip_gov_data["date"].iloc[0]
    outcome = hip_gov_data["Outcome"].iloc[0]
    category = hip_gov_data["Topic category"].iloc[0]
    vote_margin = hip_gov_data["Vote margin (% yes)"].iloc[0]
    quorum = hip_gov_data["Quorum met?"].iloc[0]
    if quorum.lower() == "Y".lower():
        quorum = "Yes"
    elif quorum.lower() == "N".lower():
        quorum = "No"
    else:
        quorum = "N/A"
    vehnt_cast = hip_gov_data["Total veHNT cast"].iloc[0]
    return vote_date, outcome, category, vote_margin, quorum, vehnt_cast

def avg_vote_margin_over_time (hip_df):
    hip_df = hip_df.copy()
    hip_df["date"] = pd.to_datetime(hip_df["date"], errors= "coerce", format="%m/%d/%y") # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html#pandas.to_datetime

    hip_df["Vote margin (% yes)"] = pd.to_numeric(hip_df["Vote margin (% yes)"].astype(str).str.replace("%", ""), errors="coerce")
    hip_df = hip_df.sort_values(by="date", ascending=True)
    monthly_avg = hip_df.groupby(hip_df["date"].dt.to_period("M"))["Vote margin (% yes)"].mean() # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.to_period.html#pandas.Series.dt.to_period

    return monthly_avg