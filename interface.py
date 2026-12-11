import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import plotly.express as px

def display_intro_message():
    ''' Displays the application title, introduction, and information about the voting data and HIPs included in the analyzer

    Args:
        None.

    Returns:
        None.
    '''

    # Website title and introduction message
    st.title("Helium Governance Analyzer")
    st.write("Welcome to the Helium Governance Analyzer.")
    st.write("This application analyzes wallet-level voting power distribution and Helium governance.")

    # Describes the data included in each file to the user
    st.header("About the Data:")
    st.markdown("""
    Each row represents **one voting record**
    The columns are as follows:
    - *owner* -- The wallet address or the account that cast the vote
    - *choices* -- The voting option selected by the owner
    - *vote power* -- The amount of voting power the owner's vote holds
    - *percentage* -- The percentage of total voting power represented by the owner's vote
    """)

    # Lists all HIPs currently included in the analyzer
    st.markdown("""
    HIPs included in the analyzer:
    - 98, 101, 102, 103, 104, 105, 106, 107, 109, 110, 112, 113, 114, 116, 117, 118, 119, 122, 123, 124, 125, 129, 130, 131, 132, 133, 134, 137, 138, 139, 140, 141, 142, 143, 144, 147, 148, 149, 150
    """)

    st.divider() # Divides sections on the website

def get_user_selection():
    ''' Displays the HIP Analyzer selection menu and allows users to select which HIP's voting data they want to analyze.

    Args:
        None.

    Returns:
        hip_selection (str): The label for the HIP selected by the user.
    '''
    st.title("HIP Analyzer")
    st.caption("Explore individual Helium Improvement Proposals (HIPs) to analyze the top wallets, voting power distribution, and decentralization.")
    st.write("")

    # Creates a bordered container for the proposal selection menu
    with st.container(border=True):
        st.subheader("Proposal Selection")

        # Creates a selection box containing all available HIPs
        hip_selection = st.selectbox("Choose a HIP to explore its voting data:", ["HIP 98", "HIP 101", "HIP 102", "HIP 103", "HIP 104", "HIP 105", "HIP 106", "HIP 107", "HIP 109", "HIP 110", "HIP 112", "HIP 113", "HIP 114", "HIP 116", "HIP 117", "HIP 118", "HIP 119", "HIP 122", "HIP 123", "HIP 124", "HIP 125", "HIP 129", "HIP 130", "HIP 131", "HIP 132", "HIP 133", "HIP 134", "HIP 137", "HIP 138", "HIP 139", "HIP 140", "HIP 141", "HIP 142", "HIP 143", "HIP 144", "HIP 147", "HIP 148", "HIP 149", "HIP 150"])

    st.write("")
    st.subheader("Top N Wallet Data")

    return hip_selection

def display_results(top_n, top_n_df, top_percent):
    ''' Displays a table/DataFrame of the top N wallets and a metric showing their combined percentage of total voting power.

    Args:
        top_n (int): Number of top wallets selected by the user.
        top_n_df (DataFrame): DataFrame containing the top N wallets.
        top_percent (float): Percentage of total voting power held by the top N wallets.
        
    Returns:
        None.
    '''
    st.write("")

    # Displays the top N wallet records in a table that is stretched to fill the full width of its parent container
    st.dataframe(top_n_df, hide_index=True, use_container_width=True)

    st.write("")
    st.write("")

    # Changes the description depending on whether one wallet or multiple wallets were selected
    with st.container(border=True):
        if top_n == 1:
            st.metric(f"**Top {top_n} Voting Power Share:**", f"{top_percent:.2f}%", f"Of total voting power belongs to the top wallet.", icon="👑")
            st.write("")
        else:
            st.metric(f"**Top {top_n} Voting Power Share:**", f"{top_percent:.2f}%", f"Of total voting power belongs to the top {top_n} wallets.", icon="👑")
            st.write("")
            st.write("")

def display_hip_dashboard(hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast):
    ''' Displays the overall Helium governance dashboard, including governance statistics, proposal outcomes, and voting participation.

    Args:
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

    Returns:
        None.
    '''
    st.header("Helium Governance")
    st.caption("Explore Helium governance trends through voting analytics, average vote margins over time, and proposal outcomes across different topic categories.")
    st.write("")
    st.write("")

    # Creates a bordered container for the governance dashboard
    with st.container(border=True):
        st.subheader("Governance Overview and Voting Analytics")

        # Displays the main governance statistics
        st.write("1. Governance Summary")
        col1, col2 = st.columns(2)
        
        with col1.container(border=True):
            st.metric("**Total HIPs**", hip_total)

        with col2.container(border=True):
            st.metric("**Approval Rate**", f"{approval_rate:.2f}%")

        # Displays quorum success rate and average vote margin
        col3, col4 = st.columns(2)

        with col3.container(border=True):
            st.metric("**Quorum Success Rate**", f"{quorum_success_rate:.2f}%")

        with col4.container(border=True):
            st.metric("**Average Vote Margin**", f"{avg_vote_margin:.2f}%")

        # Displays the number of proposals in each outcome category
        st.write("2. Proposal Outcomes")
        col5, col6, col7 = st.columns(3)

        col5.write(f"**{passed_hips}**") # Used information from: https://docs.streamlit.io/develop/api-reference/text/st.markdown
        col5.write("Passed")

        col6.write(f"**{rejected_hips}**")
        col6.write("Rejected")

        col7.write(f"**{withdrawn_hips}**")
        col7.write("Withdrawn")

        # Creates a horizontal stacked bar chart to visualize proposal outcomes
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=['HIP Outcomes'],
            x=[approval_rate],
            name='Passed',
            orientation='h'))
    
        fig.add_trace(go.Bar(
            y=['HIP Outcomes'],
            x=[rejection_rate],
            name='Rejected',
            orientation='h')),
    
        fig.add_trace(go.Bar(
            y=['HIP Outcomes'],
            x=[withdrawal_rate],
            name='Withdrawn',
            orientation='h')) # Used information from: https://plotly.com/python/horizontal-bar-charts/
        
        fig.update_layout(barmode='stack',
        height=75,
        showlegend=True,
        xaxis=dict(visible=False, range=[0,100]),
        yaxis=dict(visible=False),
        margin=dict(l=10, r=10, t=10, b=30),
        legend=dict(
            orientation='h',
            x=0.5,
            xanchor='center',
            y=-0.3)
        )
        st.plotly_chart(fig)

        # Displays total and average voting participation
        st.write("3. Voting Participation")
        col8, col9 = st.columns(2)

        # Converts total veHNT from its original value into trillions
        total_vehnt_cast_trill = total_vehnt_cast/ 1000000000000
        col8.metric("Total veHNT Cast", f"{total_vehnt_cast_trill:,.2f}T")

        # Converts average veHNT from its original value into billions
        avg_vehnt_cast_bill = avg_vehnt_cast / 1000000000
        col9.metric("Average veHNT Cast", f"{avg_vehnt_cast_bill:,.2f}B")

def display_vote_power_concentration(hip_selection, top_5, top_10, top_20, top_50, top_100):
    '''Displays a table showing the cumulative voting power concentration held by the top 5, 10, 20, 50, and 100 wallets for a selected HIP.

    Args:
        hip_selection (str): The selected label for the HIP.
        top_5 (float): Percentage of voting power held by the top 5 wallets.
        top_10 (float): Percentage of voting power held by the top 10 wallets.
        top_20 (float): Percentage of voting power held by the top 20 wallets.
        top_50 (float): Percentage of voting power held by the top 50 wallets.
        top_100 (float): Percentage of voting power held by the top 100 wallets.

    Returns:
        None.
    '''
    st.write("")
    st.subheader(f"{hip_selection} Voting Power Distribution")
    st.caption("Cumulative voting power held by the top wallet groups.")

    # Organizes the voting power concentration values into a DataFrame
    top_concentration_power = pd.DataFrame (
        {
            "Wallet Group": ["Top 5", "Top 10", "Top 20", "Top 50", "Top 100"],
            "Voting Power Concentration": [f"{top_5:.2f}%", f"{top_10:.2f}%", f"{top_20:.2f}%", f"{top_50:.2f}%", f"{top_100:.2f}%"]
        }
    )

    # Displays the concentration data in a table
    st.table(top_concentration_power, border='horizontal')

def voting_power_distribution_bar_chart(top_5, top_10, top_20, top_50, top_100):
    ''' Creates and displays a bar chart comparing the cumulative voting power concentration held by different wallet groups.

    Args:
        top_5 (float): Percentage of voting power held by the top 5 wallets.
        top_10 (float): Percentage of voting power held by the top 10 wallets.
        top_20 (float): Percentage of voting power held by the top 20 wallets.
        top_50 (float): Percentage of voting power held by the top 50 wallets.
        top_100 (float): Percentage of voting power held by the top 100 wallets.
    
    Returns:
        None.
    '''

    # Creates a bar chart to visualize voting power concentration
    fig = px.bar(x= ["Top 5", "Top 10", "Top 20", "Top 50", "Top 100"], y=[top_5, top_10, top_20, top_50, top_100],
                text_auto=True,
                labels= {
                    "x": "Wallet Group",
                    "y": "Voting Power Concentration (%)"
                },
                height=400) # Used information from: https://plotly.com/python/bar-charts/
    
    # Displays the bar chart in the Streamlit application
    st.plotly_chart(fig)

def display_governance_by_topic_category(top_cat_metrics):
    ''' Displays a grouped bar chart and table showing the distribution of passed, rejected, and withdrawn HIPs across topic categories.

    Args:
        top_cat_metrics (DataFrame): A summary DataFrame that showcases the unique HIP categories along with the counts for passed, rejected, and withdrawn proposals in each category.

    Returns:
        None.
    '''
    st.subheader("Governance by Topic Categories")
    st.caption("Visualize the distribution of HIP outcomes across topic categories, highlighting the number of proposals passed, rejected, and withdrawn within each category to identify trends.")

    # Assigns a descriptive name to the DataFrame index
    top_cat_metrics.index.name = "Categories"

    # Creates a grouped bar chart to compare proposal outcomes by category
    fig = px.histogram(top_cat_metrics, x=top_cat_metrics.index, y=["Passed", "Rejected", "Withdrawn"],
             barmode='group',
             height=400,
             labels={
                 "x": "Categories",
                 "value": "HIP Outcomes"
             }) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.index.html#pandas.DataFrame.index

    # Displays the chart and the corresponding category data table
    st.plotly_chart(fig)
    st.table(top_cat_metrics, border='horizontal')

def display_decentralization_metrics(nakamoto, nm_interpretation, gini, gini_interpretation):
    ''' Displays the Nakamoto and Gini coefficients along with their corresponding interpretations to explain voting power distribution.

    Args:
        nakamoto (int): The minimum number of wallets required to control at least 50% of total voting power.
        nm_interpretation (str): A qualitative description of voting power concentration based on the calculated coefficient.
        gini (float): The calculated Gini coefficient, where values closer to 0 indicate greater equality and values closer to 1 indicate greater inequality.
        gini_interpretation (str): A qualitative description of voting power inequality based on the calculated coefficient.
    
    Returns:
        None.
    '''

    # Creates a bordered container for the decentralization metrics
    with st.container(border=True):
        st.subheader("Decentralization Metrics")

        col1, col2 = st.columns(2)

        # Displays the Nakamoto coefficient and its interpretation
        col1.metric("Nakamoto Coefficient", nakamoto)
        col1.caption(nm_interpretation)

        # Displays the Gini coefficient and its interpretation
        col2.metric("Gini Coefficient", f"{gini:.2f}")
        col2.caption(gini_interpretation)

def get_hip_comparison_files(hip_files, wallet_data):
    ''' Retrieves governance and wallet voting data for two selected HIPs, converts the selected HIP labels into numeric identifiers, filters the governance dataset, and loads the corresponding wallet CSV files. It also removes empty columns and converts voting power values into numeric data for further calculations.

    Args:
        hip_files (DataFrame): Dataset containing HIP proposal information.
        wallet_data (dict): A dictionary where each key is a HIP proposal identifier (ex: 'HIP 98') and each value is the relative file path to its corresponding voting breakdown CSV file.

    Returns:
        tuple: A tuple containing the following data:
            hip1_selection: The selected label for the first HIP.
            hip1_gov_data: The governance data associated with the first HIP, including its voting details and results.
            wallet_data_1: The wallet-level voting data for the first HIP, including individual wallets and their voting power.
            hip2_selection: The selected label for the second HIP.
            hip2_gov_data: The governance data associated with the second HIP, including its voting details and results.
            wallet_data_2: The wallet-level voting data for the second HIP, including individual wallets and their voting power.
    '''
    st.title("HIP Comparison")
    st.caption("Compare proposals side-by-side through key metrics to evaluate differences in voter participation and decentralization.")

    # Creates two columns for selecting the HIPs to compare
    col1, col2 = st.columns(2)

    with col1:
        hip1_selection = st.selectbox("Select First HIP:", ["HIP 98", "HIP 101", "HIP 102", "HIP 103", "HIP 104", "HIP 105", "HIP 106", "HIP 107", "HIP 109", "HIP 110", "HIP 112", "HIP 113", "HIP 114", "HIP 116", "HIP 117", "HIP 118", "HIP 119", "HIP 122", "HIP 123", "HIP 124", "HIP 125", "HIP 129", "HIP 130", "HIP 131", "HIP 132", "HIP 133", "HIP 134", "HIP 137", "HIP 138", "HIP 139", "HIP 140", "HIP 141", "HIP 142", "HIP 143", "HIP 144", "HIP 147", "HIP 148", "HIP 149", "HIP 150"])
    with col2:
        hip2_selection = st.selectbox("Select Second HIP:", ["HIP 98", "HIP 101", "HIP 102", "HIP 103", "HIP 104", "HIP 105", "HIP 106", "HIP 107", "HIP 109", "HIP 110", "HIP 112", "HIP 113", "HIP 114", "HIP 116", "HIP 117", "HIP 118", "HIP 119", "HIP 122", "HIP 123", "HIP 124", "HIP 125", "HIP 129", "HIP 130", "HIP 131", "HIP 132", "HIP 133", "HIP 134", "HIP 137", "HIP 138", "HIP 139", "HIP 140", "HIP 141", "HIP 142", "HIP 143", "HIP 144", "HIP 147", "HIP 148", "HIP 149", "HIP 150"])

    # Extracts the numeric HIP identifiers from the selection labels
    hip1_num = int(hip1_selection.replace("HIP ", ""))
    hip2_num = int(hip2_selection.replace("HIP ", ""))

    # Filters the governance dataset to retrieve information for each HIP
    hip1_gov_data = hip_files.loc[hip_files["HIP #"] == hip1_num]
    hip2_gov_data = hip_files.loc[hip_files["HIP #"] == hip2_num]

    # Loads the wallet voting data for the first selected HIP
    wallet_data_1 = pd.read_csv(wallet_data[hip1_selection])

    # Removes columns that contain no data
    wallet_data_1 = wallet_data_1.dropna(axis=1, how='all')

    # Removes commas from voting power values and converts them into numeric data, invalid or missing values are converted to NaN
    wallet_data_1["Vote Power"] = pd.to_numeric(
    wallet_data_1["Vote Power"].astype(str).str.replace(",", "", regex=False), errors="coerce")

    # Loads and cleans the wallet voting data for the second selected HIP
    wallet_data_2 = pd.read_csv(wallet_data[hip2_selection])
    wallet_data_2 = wallet_data_2.dropna(axis=1, how='all')
    wallet_data_2["Vote Power"] = pd.to_numeric(
    wallet_data_2["Vote Power"].astype(str).str.replace(",", "", regex=False), errors="coerce")

    return hip1_selection, hip1_gov_data, wallet_data_1, hip2_selection, hip2_gov_data, wallet_data_2

def display_two_hip_comparison_table(hip1_selection, hip1_vote_date, hip1_outcome, hip1_category, hip1_vote_margin, hip1_quorum, hip1_vehnt_cast, hip2_selection, hip2_vote_date, hip2_outcome, hip2_category, hip2_vote_margin, hip2_quorum, hip2_vehnt_cast):
    ''' Displays a side-by-side comparison of two HIPs using their voting dates, outcomes, topic categories, vote margins, quorum status, and total veHNT cast.

    Args:
        hip1_selection (str): The selected label for the first HIP.
        hip1_vote_date (str): Date of the proposal vote.
        hip1_outcome (str): The proposal's voting outcome.
        hip1_category (str): The proposal's topic category.
        hip1_vote_margin (float): The percentage voting margin.
        hip1_quorum (str): The quorum status, standardized as 'Yes', 'No', or 'N/A'.
        hip1_vehnt_cast (float): Total amount of veHNT cast on the proposal.
        hip2_selection (str): The selected label for the second HIP.
        hip2_vote_date (str): Date of the proposal vote.
        hip2_outcome (str): The proposal's voting outcome.
        hip2_category (str): The proposal's topic category.
        hip2_vote_margin (float): The percentage voting margin.
        hip2_quorum (str): The quorum status, standardized as 'Yes', 'No', or 'N/A'.
        hip2_vehnt_cast (float): Total amount of veHNT cast on the proposal.

    Returns:
        None.
    '''
    st.write("")
    st.write("")

    # Creates a bordered container for the comparison table
    with st.container(border=True):

        # Creates three columns for the metric labels and HIP values
        col1, col2, col3 = st.columns(3)
        col2.write(f"**{hip1_selection}**")
        col3.write(f"**{hip2_selection}**")

        # Displays the voting dates for both HIPs
        col4, col5, col6 = st.columns(3)
        col4.write("**Date**")
        col5.write(f"{hip1_vote_date}")
        col6.write(f"{hip2_vote_date}")

        # Displays the proposal outcomes
        col7, col8, col9 = st.columns(3)
        col7.write("**Outcome**")
        col8.write(f"{hip1_outcome}")
        col9.write(f"{hip2_outcome}")

        # Displays the topic categories
        col10, col11, col12 = st.columns(3)
        col10.write("**Topic Category**")
        col11.write(f"{hip1_category}")
        col12.write(f"{hip2_category}")

        # Displays the voting margins
        col13, col14, col15 = st.columns(3)
        col13.write("**Vote Margin (% Yes)**")
        col14.write(f"{hip1_vote_margin}")
        col15.write(f"{hip2_vote_margin}")

        # Displays whether each proposal successfully met quorum
        col16, col17, col18 = st.columns(3)
        col16.write("**Quorum Met?**")
        col17.write(f"{hip1_quorum}")
        col18.write(f"{hip2_quorum}")

        # Displays the total amount of veHNT cast for each HIP
        col19, col20, col21 = st.columns(3)
        col19.write("**Total veHNT Cast**")
        col20.write(f"{hip1_vehnt_cast:,.2f}")
        col21.write(f"{hip2_vehnt_cast:,.2f}")

def display_two_hip_comparison_concentration(hip1_selection, hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100, hip2_selection, hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100):
    ''' Displays and compares voting power concentration between two HIPs. Creates a table and grouped bar chart showing the percentage of voting power held by the top 5, 10, 20, 50, and 100 participants for each HIP.

    Args:
        hip1_selection (str): The selected label for the first HIP.
        hip1_top_5 (float): Percentage of voting power held by the top 5 wallets in HIP 1.
        hip1_top_10 (float): Percentage of voting power held by the top 10 wallets in HIP 1.
        hip1_top_20 (float): Percentage of voting power held by the top 20 wallets in HIP 1.
        hip1_top_50 (float): Percentage of voting power held by the top 50 wallets in HIP 1.
        hip1_top_100 (float): Percentage of voting power held by the top 100 wallets in HIP 1.
        hip2_selection (str): The selected label for the second HIP.
        hip2_top_5 (float): Percentage of voting power held by the top 5 wallets in HIP 2.
        hip2_top_10 (float): Percentage of voting power held by the top 10 wallets in HIP 2.
        hip2_top_20 (float): Percentage of voting power held by the top 20 wallets in HIP 2.
        hip2_top_50 (float): Percentage of voting power held by the top 50 wallets in HIP 2.
        hip2_top_100 (float): Percentage of voting power held by the top 100 wallets in HIP 2.

    Returns:
        None.
    '''

        # Organize the concentration values for both HIPs into a dictionary.
        top_n_data = {hip1_selection: [hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100], hip2_selection: [hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100]}

        # Create a DataFrame with each top-N group as an index.
        top_comparison = pd.DataFrame(data=top_n_data, index=["Top 5", "Top 10", "Top 20", "Top 50", "Top 100"])
        
        st.table(top_comparison, border='horizontal')
        
        # Create a grouped bar chart to compare concentration across both HIPS.
        fig = px.bar(top_comparison, x=top_comparison.index, y=[hip1_selection, hip2_selection], text_auto=True, barmode="group", labels= {
            "x": "Top N",
            "value": "Concentration",
            "variable": "HIP"
        })
    
        # Set the axis and legend titles.
        fig.update_layout(
            xaxis_title = "Top N",
            yaxis_title = "Concentration (%)",
            legend_title = "HIP"
        )
        
        st.plotly_chart(fig)

def display__comparison_decentralization_metrics(hip1_selection, hip1_nakamoto, hip1_nm_interpretation, hip1_gini, hip1_gini_interpretation, hip2_selection, hip2_nakamoto, hip2_nm_interpretation, hip2_gini, hip2_gini_interpretation):
    ''' Displays and interprets decentralization metrics for two HIPs, presenting the Nakamoto and Gini coefficients side by side, followed by a comparison explaining which HIP has greater voting power concentration and which has a more equal distribution of voting power.

    Args:
        hip1_selection (str): The selected label for the first HIP.
        hip1_nakamoto (int): The minimum number of wallets required to control at least 50% of total voting power for HIP 1.
        hip1_nm_interpretation (str): A qualitative description of voting power concentration based on the calculated coefficient for HIP 1.
        hip1_gini (float): The calculated Gini coefficient, where values closer to 0 indicate greater equality and values closer to 1 indicate greater inequality for HIP 1.
        hip1_gini_interpretation (str): A qualitative description of voting power inequality based on the calculated coefficient for HIP 1.
        hip2_selection (str): The selected label for the second HIP.
        hip2_nakamoto (int): The minimum number of wallets required to control at least 50% of total voting power for HIP 2.
        hip2_nm_interpretation (str): A qualitative description of voting power concentration based on the calculated coefficient for HIP 2.
        hip2_gini (float): The calculated Gini coefficient, where values closer to 0 indicate greater equality and values closer to 1 indicate greater inequality for HIP 2.
        hip2_gini_interpretation (str): A qualitative description of voting power inequality based on the calculated coefficient for HIP 2.

    Returns:
        None.
    '''

    # Creates a bordered container for the comparison table
    with st.container(border=True):

        # Create columns to display the two HIPs and their corresponding metrics.
        col1, col2, col3 = st.columns(3)
        col2.write(f"**{hip1_selection}**")
        col3.write(f"**{hip2_selection}**")

        # Displays the nakamoto coefficient for both HIPs
        col4, col5, col6 = st.columns(3)
        col4.write("**Nakamoto Coefficient**")
        col5.write(f"**{hip1_nakamoto}**")
        col6. write(f"**{hip2_nakamoto}**")

        # Displays the gini coefficient for both HIPs
        col7, col8, col9 = st.columns(3)
        col7.write("**Gini Coefficient**")
        col8.write(f"**{hip1_gini:.2f}%**")
        col9.write(f"**{hip2_gini:.2f}%**")

        st.write("")
        st.write("")

        # Compare Nakamoto coefficients to determine which HIP has greater voting power concentration.
        if hip1_nakamoto < hip2_nakamoto:
            string1 = "HIP 1 has a lower Nakamoto coefficient than HIP 2, meaning it requires fewer participants to reach the threshold of voting power and therefore has greater voting power concentration. "
        elif hip1_nakamoto > hip2_nakamoto:
            string1 = "HIP 2 has a lower Nakamoto coefficient than HIP 1, meaning it requires fewer participants to reach the threshold of voting power and therefore has greater voting power concentration. "
        else:
            string1 = "Both HIPs have the same Nakamoto coefficient, indicating an equal level of concentration in terms of the number of participants needed to reach the voting threshold. "

        # Compare Gini coefficients to determine which HIP has more equal voting power distribution.
        if hip1_gini < hip2_gini:
            string2 = "HIP 1 has a lower Gini coefficient than HIP 2, indicating a more equal distribution of voting power."
        elif hip1_gini > hip2_gini:
            string2 = "HIP 2 has a lower Gini coefficient than HIP 1, indicating a more equal distribution of voting power."
        else:
            string2 = "Both HIPs have the same Gini coefficient, indicating an equal distribution of voting power."

        # Display the combined interpretation of both decentralization metrics.
        st.write(string1 + string2)


def display_avg_vote_margin_over_time(monthly_averages):
    ''' Displays a line chart showing the average vote margin over time by converting the DataFrame index to datetime format and plotting the monthly average percentage of 'Yes' votes over time.

    Args:
        monthly_averages (pandas.Series): A Series containing the average voting margin for each month, indexed by monthly periods in chronological order.

    Returns:
        None.
    '''

    # Convert the index to datetime format so it can be used as the chart's x-axis.
    monthly_averages.index = pd.to_datetime(monthly_averages.index.astype(str))

    # Create a line chart to show changes in average voting percentages over time.
    fig = px.line(monthly_averages, x=monthly_averages.index, y=monthly_averages.values, labels= {
        "x": "Year",
        "y": "Average 'Yes' Votes (%)"
    })
    
    st.plotly_chart(fig)

    # Explain what the chart represents to the user.
    st.caption("A visual representation of how the average percentage of 'Yes' votes changes over time")
    st.write("")
    st.write("")