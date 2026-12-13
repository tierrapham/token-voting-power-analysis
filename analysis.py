import pandas as pd


def top_n_voting_power (df, top_n):
    ''' Identifies the top N wallets with the highest voting power and calculates their combined percentage of the total voting power.

    Args:
        df (pandas.DataFrame):  A DataFrame containing the selected HIP's voting data.
        top_n (int): The number of wallets to include in the analysis.

    Returns:
        tuple: A tuple containing the following metrics:
            - top_n_df: DataFrame containing the top N wallets.
            - top_percent: Percentage of total voting power held by the top N wallets.
    '''
    # Creates a copy to avoid modifying the original DataFrame.
    df = df.copy()

    # Checks whether the DataFrame is empty.
    if len(df) == 0:
        return None, "No voting data available."

    # Ensures the selected number of wallets is greater than zero.
    if top_n <= 0:
        return None, "Please select a top N value greater than zero."

    # Removes commas and converts voting power values into numeric data, invalid or missing values are converted to NaN.
    df["Vote Power"] = pd.to_numeric(df["Vote Power"].astype(str).str.replace(',', '', regex=False), errors="coerce") 

    # Sums the voting power of all owners/voting records
    total_vote_power = df["Vote Power"].sum()

    # Prevents division by zero when calculating voting power concentration.
    if total_vote_power == 0:
        return None, "Total voting power is zero."

    # Selects the wallets with the highest voting power.
    top_n_df = df.nlargest(top_n, "Vote Power") 
    
    # Sums the voting power of the top N wallets (chosen by the user)
    top_n_vote_power = top_n_df["Vote Power"].sum()

    # Determines the total percentage of voting power that belongs to the top N wallets (there is also a 'Percentage' column that is very helpful in simply expressing the percentage of total voting power belonging to each voting record. However, after comparing the two methods (using the sum of the 'Percentage' column; and manually calculating the percentage by summing the top N wallets voting power, the total overall voting power, and dividing the two) it was observed that the two values were not always exact equivalents. It seems that the 'Percentage' column may be filled with pre-rounded decimals causing slight value differences. Therefore, to ensure the most accurate values and findings, the manual calculation method was chosen)

    top_percent = (top_n_vote_power/total_vote_power)*100 

    return top_n_df, top_percent


def hip_dashboard_metrics(hip_df):
    ''' Calculates key governance metrics (proposal outcomes, quorum participation, voting margins, and veHNT participation) for the HIP proposal dashboard.

    Args:
        hip_df (pandas.DataFrame): A DataFrame containing HIP proposal information with columns:'HIP #', 'Outcome', 'Quorum met?', 'Vote margin (% yes)', and 'Total veHNT cast'.

    Returns:
        tuple: A tuple containing the following metrics:
            - hip_total (int): Total number of HIP proposals.
            - passed_hips (int): Number of proposals that passed.
            - rejected_hips (int): Number of proposals that failed.
            - withdrawn_hips (int): Number of withdrawn proposals.
            - approval_rate (float): Percentage of proposals passed.
            - rejection_rate (float): Percentage of proposals rejected.
            - withdrawal_rate (float): Percentage of proposals withdrawn.
            - met_quorum_hips (int): Number of proposals that met quorum.
            - not_met_quorum_hips (int): Number of proposals that did not meet quorum.
            - quorum_success_rate (float): Percentage of proposals that met quorum.
            - avg_vote_margin (float): Average voting margin.
            - median_vote_margin (float): Median voting margin.
            - total_vehnt_cast (float): Total veHNT cast across proposals.
            - avg_vehnt_cast (float): Average veHNT cast per proposal.
    '''
    # Creates a copy to avoid modifying the original DataFrame.
    hip_df = hip_df.copy()

    # Checks whether the DataFrame is empty.
    if len(hip_df) == 0:
        return None

    # Calculates the total number of HIP proposals.
    hip_total = len(hip_df['HIP #'])

     # Counts proposals according to their recorded outcomes.
    passed_hips = (hip_df['Outcome'].str.strip().str.lower() == 'pass').sum()
    rejected_hips = (hip_df['Outcome'].str.strip().str.lower() == 'fail').sum()
    withdrawn_hips = (hip_df['Outcome'].str.strip().str.lower() == 'withdrawn').sum()

     # Calculates the percentage of proposals in each outcome category.
    approval_rate = (passed_hips / hip_total) * 100
    rejection_rate = (rejected_hips / hip_total) * 100
    withdrawal_rate = (withdrawn_hips / hip_total) * 100

    # Counts the proposals that successfully met quorum.
    met_quorum_hips = (hip_df['Quorum met?'].str.strip().str.lower() == 'y').sum()

    # Calculates the percentage of proposals that met quorum.
    quorum_success_rate = (met_quorum_hips / hip_total) * 100

    # Removes percentage symbols before converting voting margins into numeric values.
    hip_df['Vote margin (% yes)'] = (hip_df['Vote margin (% yes)'].str.replace('%', ''))

    # Calculates the average voting margin.
    avg_vote_margin = pd.to_numeric(hip_df['Vote margin (% yes)']).mean()

    # Converts total and average participation statistics.
    total_vehnt_cast = pd.to_numeric(hip_df['Total veHNT cast']).sum()
    avg_vehnt_cast = pd.to_numeric(hip_df['Total veHNT cast']).mean()
    
    return hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast


def voting_power_concentration(df):
    ''' Measures the concentration of voting power among the largest wallets by calculating the combined percentage of total voting power controlled by the top 5, 10, 20, 50, and 100 wallets.

    Args:
        df (pandas.DataFrame): A DataFrame containing wallet voting records.

    Returns:
        tuple: A tuple containing the following metrics:
            - top_5 (float): Percentage of voting power held by the top 5 wallets.
            - top_10 (float): Percentage of voting power held by the top 10 wallets.
            - top_20 (float): Percentage of voting power held by the top 20 wallets.
            - top_50 (float): Percentage of voting power held by the top 50 wallets.
            - top_100 (float): Percentage of voting power held by the top 100 wallets.
    '''
    # Creates a copy to avoid modifying the original DataFrame.
    df = df.copy()

    # Checks whether the DataFrame is empty.
    if len(df) == 0:
        return None, None, None, None, None

    # Removes commas and converts voting power values into numeric data.
    df["Vote Power"] = pd.to_numeric(df["Vote Power"].astype(str).str.replace(',', '', regex=False), errors="coerce")

    # Calculates the total voting power across all wallets.
    total_vote_power = df["Vote Power"].sum()

    # Prevents division by zero when calculating concentration percentages.
    if total_vote_power == 0:
        return None, None, None, None, None

    # Calculates the percentage of voting power held by the top 5 wallets.
    top_5_wallets = df.nlargest(5, "Vote Power")
    top_5_vote_power_sum = top_5_wallets["Vote Power"].sum()
    top_5 = (top_5_vote_power_sum / total_vote_power) * 100

    # Calculates the percentage of voting power held by the top 10 wallets.
    top_10_wallets = df.nlargest(10, "Vote Power")
    top_10_vote_power_sum = top_10_wallets["Vote Power"].sum()
    top_10 = (top_10_vote_power_sum / total_vote_power) * 100

    # Calculates the percentage of voting power held by the top 20 wallets.
    top_20_wallets = df.nlargest(20, "Vote Power")
    top_20_vote_power_sum = top_20_wallets["Vote Power"].sum()
    top_20 = (top_20_vote_power_sum / total_vote_power) * 100

    # Calculates the percentage of voting power held by the top 50 wallets.
    top_50_wallets = df.nlargest(50, "Vote Power")
    top_50_vote_power_sum = top_50_wallets["Vote Power"].sum()
    top_50 = (top_50_vote_power_sum / total_vote_power) * 100

    # Calculates the percentage of voting power held by the top 100 wallets.
    top_100_wallets = df.nlargest(100, "Vote Power")
    top_100_vote_power_sum = top_100_wallets["Vote Power"].sum()
    top_100 = (top_100_vote_power_sum / total_vote_power) * 100

    return top_5, top_10, top_20, top_50, top_100


def governance_by_topic_category (wallet_hip_data):
    ''' Categorizes HIP governance outcomes according to their topic categories, calculates the number of passed and rejected proposals within each topic category, and creates a summary DataFrame displaying the results.

    Args:
        wallet_hip_data (pandas.DataFrame): A DataFrame containing HIP proposal information for proposals with available wallet voting data.

    Returns:
        pandas.DataFrame: A summary DataFrame that showcases the unique HIP categories along with the counts for passed, rejected, and withdrawn proposals in each category.
    '''
    # Counts passed proposals within each topic category.
    passed_hips = wallet_hip_data.loc[wallet_hip_data['Outcome'].str.strip().str.lower() == 'pass', 'Topic category'].value_counts()

    # Counts rejected proposals within each topic category.
    rejected_hips = wallet_hip_data.loc[wallet_hip_data['Outcome'].str.strip().str.lower() == 'fail', 'Topic category'].value_counts()

    # Counts withdrawn proposals within each topic category.
    withdrawn_hips = wallet_hip_data.loc[wallet_hip_data['Outcome'].str.strip().str.lower() == 'withdraw', 'Topic category'].value_counts()

    # Identifies all unique topic categories in the dataset.
    categories = []
    for item in wallet_hip_data["Topic category"]:
        if item not in categories:
            categories.append(item)

    # Creates an empty DataFrame to store the proposal outcome counts for each category.
    topic_categories = pd.DataFrame (index=categories, columns=['Passed', 'Rejected', 'Withdrawn']) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame

    # Populates the summary DataFrame with the corresponding outcome counts.
    for category in categories:
        topic_categories.loc[category, 'Passed'] = (passed_hips.get(category, 0)) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.get.html#pandas.DataFrame.get
        
        topic_categories.loc[category, 'Rejected'] = (rejected_hips.get(category, 0))

        topic_categories.loc[category, 'Withdrawn'] = withdrawn_hips.get(category, 0)
    
    return topic_categories


def nakamoto_coefficient(hip_file):
    ''' Calculates the Nakamoto coefficient (the minimum number of wallets required to collectively control at least 50% of total voting power) to measure voting power concentration. It also provides a qualitative interpretation of the resulting concentration level.

    Args:
        hip_file (pandas.DataFrame): A DataFrame containing wallet voting records.

    Returns:
        tuple: A tuple containing the following data:
            - nakamoto (int): The minimum number of wallets required to control at least 50% of total voting power.
            - interpretation (str): A qualitative description of voting power concentration based on the calculated coefficient.
    '''
    # Creates a copy to avoid modifying the original DataFrame.
    hip_file = hip_file.copy()

    # Checks whether the DataFrame is empty.
    if len(hip_file) == 0:
        return None, "Cannot calculate Nakamoto coefficient because there is no voting data."

    # Checks whether there are any negative percentages in the DataFrame.
    if (hip_file["Percentage"] < 0).any():
        return None, "Cannot calculate Nakamoto coefficient because negative percentages were found."

    # Sorts wallets from highest to lowest voting power.
    hip_file = hip_file.sort_values(by="Percentage", ascending=False) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sort_values.html

    # Calculates the cumulative voting power held by wallets.
    cumulative_percent = hip_file["Percentage"].cumsum()

    # Identifies the minimum number of wallets required to reach at least 50%.
    nakamoto = (cumulative_percent < 50).sum() + 1

    # Provides a qualitative interpretation based on the calculated coefficient.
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
    ''' Sorts wallets by voting power and calculates the Gini coefficient to evaluate how evenly voting power is distributed. It also provides a qualitative interpretation of the resulting level of inequality.

    Args:
        hip_file (pandas.DataFrame): A DataFrame containing wallet voting records.

    Returns:
        tuple: A tuple containing the following data:
            - gini (float): The calculated Gini coefficient, where values closer to 0 indicate greater equality and values closer to 1 indicate greater inequality.
            - interpretation (str): A qualitative description of voting power inequality based on the calculated coefficient.
    '''
    # Creates a copy to avoid modifying the original DataFrame.
    hip_file = hip_file.copy()

    # Checks whether the DataFrame is empty.
    if len(hip_file) == 0:
        return None, "Cannot calculate Gini coefficient because there is no voting data."

    # Removes commas and converts voting power values into numeric data.
    hip_file["Vote Power"] = pd.to_numeric(hip_file["Vote Power"].astype(str).str.replace(',', '', regex=False), errors="coerce")

    # Checks whether there are any negative voting power values in the DataFrame.
    if (hip_file["Vote Power"] < 0).any():
        return None, "Cannot calculate Gini coefficient because negative voting power values were found."

    # Sorts wallets from the lowest to the highest voting power.
    hip_file = hip_file.sort_values(by="Vote Power", ascending=True)

    # Calculates the total voting power across all wallets.
    total_voting_weight = hip_file["Vote Power"].sum()

    # Determines the number of wallets included in the calculation.
    n = len(hip_file["Vote Power"])

    # Calculates the weighted sum of voting power using each wallet's rank.
    total = 0
    for i in range (1, n + 1):
        total = total + (i * hip_file["Vote Power"].iloc[i - 1])

    # Calculates the Gini coefficient using the sorted voting power values.
    gini = ((2 * total) / (n * total_voting_weight)) - ((n + 1) / n)

    # Provides a qualitative interpretation based on the calculated Gini coefficient.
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
    ''' Retrieves the proposal's voting date, outcome, topic category, voting margin, quorum status, and total veHNT cast for comparison.
    It also standardizes the quorum status into a more readable format.

    Args:
        hip_gov_data (pandas.DataFrame): A DataFrame containing a single row of governance information for the respective selected HIP proposal

    Returns:
        tuple: A tuple containing the following metrics:
            - vote_date: Date of the proposal vote.
            - outcome: The proposal's voting outcome.
            - category: The proposal's topic category.
            - vote_margin: The percentage voting margin.
            - quorum (str): The quorum status, standardized as 'Yes', 'No', or 'N/A'.
            - vehnt_cast: Total amount of veHNT cast on the proposal.
    '''
    # Checks whether the DataFrame is empty.
    if len(hip_gov_data) == 0:
        return None, None, None, None, None, None

     # Retrieves the proposal's governance information from the first row.
    vote_date = hip_gov_data["date"].iloc[0]
    outcome = hip_gov_data["Outcome"].iloc[0]
    category = hip_gov_data["Topic category"].iloc[0]
    vote_margin = hip_gov_data["Vote margin (% yes)"].iloc[0]

    # Standardizes the quorum status into readable Yes, No, or N/A values.
    quorum = hip_gov_data["Quorum met?"].iloc[0]
    if quorum.lower() == "Y".lower():
        quorum = "Yes"
    elif quorum.lower() == "N".lower():
        quorum = "No"
    else:
        quorum = "N/A"

    # Retrieves the total amount of veHNT cast for the proposal.    
    vehnt_cast = hip_gov_data["Total veHNT cast"].iloc[0]

    return vote_date, outcome, category, vote_margin, quorum, vehnt_cast


def avg_vote_margin_over_time (hip_df):
    ''' Calculates the average HIP voting margin for each month.

    Args:
        hip_df (pandas.DataFrame): A DataFrame containing HIP proposal information.

    Returns:
        pandas.Series: A Series containing the average voting margin for each month, indexed by monthly periods in chronological order.
    '''
    # Creates a copy to avoid modifying the original DataFrame.
    hip_df = hip_df.copy()

    # Checks whether the DataFrame is empty.
    if len(hip_df) == 0:
        return None, "Empty dataset."

    # Converts proposal dates into datetime values, invalid dates are converted to NaT.
    hip_df["date"] = pd.to_datetime(hip_df["date"], errors= "coerce", format="%m/%d/%y") # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html#pandas.to_datetime

    # Removes percentage symbols and converts voting margins into numeric values, invalid voting margins are converted to NaN.
    hip_df["Vote margin (% yes)"] = pd.to_numeric(hip_df["Vote margin (% yes)"].astype(str).str.replace("%", ""), errors="coerce") 

    # Sorts proposals chronologically according to their voting dates.
    hip_df = hip_df.sort_values(by="date", ascending=True)

    # Groups proposals by month and calculates the average voting margin for each month.
    monthly_avg = hip_df.groupby(hip_df["date"].dt.to_period("M"))["Vote margin (% yes)"].mean() # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.Series.dt.to_period.html#pandas.Series.dt.to_period

    return monthly_avg