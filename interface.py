import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import plotly.express as px

def display_intro_message():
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

    st.markdown("""
    HIPs included in the analyzer:
    - 98, 101, 102, 103, 104, 105, 106, 107, 109, 110, 112, 113, 114, 116, 117, 118, 119, 122, 123, 124, 125, 129, 130, 131, 132, 133, 134, 137, 138, 139, 140, 141, 142, 143, 144, 147, 148, 149, 150
    """)
    st.divider() # Divides sections on the website

def get_user_selection():
    st.title("HIP Analyzer") # A subheader for the Top N Wallets section
    st.caption("Explore individual Helium Improvement Proposals (HIPs) to analyze the top wallets, voting power distribution, and decentralization.")
    st.write("")

    with st.container(border=True):
        st.subheader("Proposal Selection")
        hip_selection = st.selectbox("Choose a HIP to explore its voting data:", ["HIP 98", "HIP 101", "HIP 102", "HIP 103", "HIP 104", "HIP 105", "HIP 106", "HIP 107", "HIP 109", "HIP 110", "HIP 112", "HIP 113", "HIP 114", "HIP 116", "HIP 117", "HIP 118", "HIP 119", "HIP 122", "HIP 123", "HIP 124", "HIP 125", "HIP 129", "HIP 130", "HIP 131", "HIP 132", "HIP 133", "HIP 134", "HIP 137", "HIP 138", "HIP 139", "HIP 140", "HIP 141", "HIP 142", "HIP 143", "HIP 144", "HIP 147", "HIP 148", "HIP 149", "HIP 150"]) # Creates a selection box for the user to select the proposal voting data they wish to analyze

    st.write("")
    st.subheader("Top N Wallet Data")

    return hip_selection

def display_results(top_n, top_n_df, top_percent):
    st.write("")
    st.dataframe(top_n_df, hide_index=True, use_container_width=True) #Showcase a dataframe visualization of the top N wallets

    st.write("")
    st.write("")
    # Alters the verbage of the total percentage message depending on the number of top wallets chosen by the user
    with st.container(border=True):
        if top_n == 1:
            st.metric(f"**Top {top_n} Voting Power Share:**", f"{top_percent:.2f}%", f"Of total voting power belongs to the top wallet.", icon="👑")
            st.write("")
        else:
            st.metric(f"**Top {top_n} Voting Power Share:**", f"{top_percent:.2f}%", f"Of total voting power belongs to the top {top_n} wallets.", icon="👑")
            st.write("")
            st.write("")


def display_hip_dashboard(hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast):#, top_passed_category):
    st.header("Helium Governance")
    st.caption("Explore Helium governance trends through voting analytics, average vote margins over time, and proposal outcomes across different topic categories.")
    st.write("")
    st.write("")
    with st.container(border=True):
        st.subheader("Governance Overview and Voting Analytics")

        st.write("1. Governance Summary")
        col1, col2 = st.columns(2)
        with col1.container(border=True):
            st.metric("**Total HIPs**", hip_total)
        with col2.container(border=True):
            st.metric("**Approval Rate**", f"{approval_rate:.2f}%")

        col3, col4 = st.columns(2)
        with col3.container(border=True):
            st.metric("**Quorum Success Rate**", f"{quorum_success_rate:.2f}%")
        with col4.container(border=True):
            st.metric("**Average Vote Margin**", f"{avg_vote_margin:.2f}%")

        st.write("2. Proposal Outcomes")
        col5, col6, col7 = st.columns(3)
        col5.write(f"**{passed_hips}**") # Used information from: https://docs.streamlit.io/develop/api-reference/text/st.markdown
        col5.write("Passed")
        col6.write(f"**{rejected_hips}**")
        col6.write("Rejected")
        col7.write(f"**{withdrawn_hips}**")
        col7.write("Withdrawn")
        fig = go.Figure()
        fig.add_trace(go.Bar(
            y=['HIP Outcomes'],
            x=[approval_rate],
            name='Passed',
            orientation='h'))
            #marker=dict(color='green')
    
        fig.add_trace(go.Bar(
            y=['HIP Outcomes'],
            x=[rejection_rate],
            name='Rejected',
            orientation='h')),
            #marker=dict(color='red')
    
        fig.add_trace(go.Bar(
            y=['HIP Outcomes'],
            x=[withdrawal_rate],
            name='Withdrawn',
            orientation='h'))
            #marker=dict(color='gray')
         # Used information from: https://plotly.com/python/horizontal-bar-charts/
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

        st.write("3. Voting Participation")
        col8, col9 = st.columns(2)
        total_vehnt_cast_trill = total_vehnt_cast/ 1000000000000
        col8.metric("Total veHNT Cast", f"{total_vehnt_cast_trill:,.2f}T")
        avg_vehnt_cast_bill = avg_vehnt_cast / 1000000000
        col9.metric("Average veHNT Cast", f"{avg_vehnt_cast_bill:,.2f}B")

def display_vote_power_concentration(hip_selection, top_5, top_10, top_20, top_50, top_100):
    st.write("")
    st.subheader(f"{hip_selection} Voting Power Distribution")
    st.caption("Cumulative voting power held by the top wallet groups.")

    top_concentration_power = pd.DataFrame (
        {
            "Wallet Group": ["Top 5", "Top 10", "Top 20", "Top 50", "Top 100"],
            "Voting Power Concentration": [f"{top_5:.2f}%", f"{top_10:.2f}%", f"{top_20:.2f}%", f"{top_50:.2f}%", f"{top_100:.2f}%"]
        }
    )

    st.table(top_concentration_power, border='horizontal')

def voting_power_distribution_bar_chart(top_5, top_10, top_20, top_50, top_100):
    fig = px.bar(x= ["Top 5", "Top 10", "Top 20", "Top 50", "Top 100"], y=[top_5, top_10, top_20, top_50, top_100],
                text_auto=True,
                labels= {
                    "x": "Wallet Group",
                    "y": "Voting Power Concentration (%)"
                },
                height=400) # Used information from: https://plotly.com/python/bar-charts/
    st.plotly_chart(fig)

def display_governance_by_topic_category(top_cat_metrics):
    st.subheader("Governance by Topic Categories")
    st.caption("Visualize the distribution of HIP outcomes across topic categories, highlighting the number of proposals passed, rejected, and withdrawn within each category to identify trends.")
    top_cat_metrics.index.name = "Categories"

    fig = px.histogram(top_cat_metrics, x=top_cat_metrics.index, y=["Passed", "Rejected", "Withdrawn"],
             barmode='group',
             height=400,
             labels={
                 "x": "Categories",
                 "value": "HIP Outcomes"
             }) # Used information from: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.index.html#pandas.DataFrame.index
    
    st.plotly_chart(fig)
    st.table(top_cat_metrics, border='horizontal')
def display_decentralization_metrics(nakamoto, nm_interpretation, gini, gini_interpretation):
    with st.container(border=True):
        st.subheader("Decentralization Metrics")
        col1, col2 = st.columns(2)
        col1.metric("Nakamoto Coefficient", nakamoto)
        col1.caption(nm_interpretation)
        col2.metric("Gini Coefficient", f"{gini:.2f}")
        col2.caption(gini_interpretation)

def get_hip_comparison_files(hip_files, wallet_data):
    st.title("HIP Comparison")
    st.caption("Compare proposals side-by-side through key metrics to evaluate differences in voter participation and decentralization.")
    col1, col2 = st.columns(2)
    with col1:
        hip1_selection = st.selectbox("Select First HIP:", ["HIP 98", "HIP 101", "HIP 102", "HIP 103", "HIP 104", "HIP 105", "HIP 106", "HIP 107", "HIP 109", "HIP 110", "HIP 112", "HIP 113", "HIP 114", "HIP 116", "HIP 117", "HIP 118", "HIP 119", "HIP 122", "HIP 123", "HIP 124", "HIP 125", "HIP 129", "HIP 130", "HIP 131", "HIP 132", "HIP 133", "HIP 134", "HIP 137", "HIP 138", "HIP 139", "HIP 140", "HIP 141", "HIP 142", "HIP 143", "HIP 144", "HIP 147", "HIP 148", "HIP 149", "HIP 150"])
    with col2:
        hip2_selection = st.selectbox("Select Second HIP:", ["HIP 98", "HIP 101", "HIP 102", "HIP 103", "HIP 104", "HIP 105", "HIP 106", "HIP 107", "HIP 109", "HIP 110", "HIP 112", "HIP 113", "HIP 114", "HIP 116", "HIP 117", "HIP 118", "HIP 119", "HIP 122", "HIP 123", "HIP 124", "HIP 125", "HIP 129", "HIP 130", "HIP 131", "HIP 132", "HIP 133", "HIP 134", "HIP 137", "HIP 138", "HIP 139", "HIP 140", "HIP 141", "HIP 142", "HIP 143", "HIP 144", "HIP 147", "HIP 148", "HIP 149", "HIP 150"])

    hip1_num = int(hip1_selection.replace("HIP ", ""))
    hip2_num = int(hip2_selection.replace("HIP ", ""))

    hip1_gov_data = hip_files.loc[hip_files["HIP #"] == hip1_num]
    hip2_gov_data = hip_files.loc[hip_files["HIP #"] == hip2_num]
    wallet_data_1 = pd.read_csv(wallet_data[hip1_selection])
    wallet_data_1 = wallet_data_1.dropna(axis=1, how='all')
    wallet_data_1["Vote Power"] = pd.to_numeric(
    wallet_data_1["Vote Power"].astype(str).str.replace(",", "", regex=False), errors="coerce")
    wallet_data_2 = pd.read_csv(wallet_data[hip2_selection])
    wallet_data_2 = wallet_data_2.dropna(axis=1, how='all')
    wallet_data_2["Vote Power"] = pd.to_numeric(
    wallet_data_2["Vote Power"].astype(str).str.replace(",", "", regex=False), errors="coerce")
    return hip1_selection, hip1_gov_data, wallet_data_1, hip2_selection, hip2_gov_data, wallet_data_2

def display_two_hip_comparison_table(hip1_selection, hip1_vote_date, hip1_outcome, hip1_category, hip1_vote_margin, hip1_quorum, hip1_vehnt_cast, hip2_selection, hip2_vote_date, hip2_outcome, hip2_category, hip2_vote_margin, hip2_quorum, hip2_vehnt_cast):
    st.write("")
    st.write("")
    with st.container(border=True):
        col1, col2, col3 = st.columns(3)
        col2.write(f"**{hip1_selection}**")
        col3.write(f"**{hip2_selection}**")

        col4, col5, col6 = st.columns(3)
        col4.write("**Date**")
        col5.write(f"{hip1_vote_date}")
        col6.write(f"{hip2_vote_date}")

        col7, col8, col9 = st.columns(3)
        col7.write("**Outcome**")
        col8.write(f"{hip1_outcome}")
        col9.write(f"{hip2_outcome}")

        col10, col11, col12 = st.columns(3)
        col10.write("**Topic Category**")
        col11.write(f"{hip1_category}")
        col12.write(f"{hip2_category}")

        col13, col14, col15 = st.columns(3)
        col13.write("**Vote Margin (% Yes)**")
        col14.write(f"{hip1_vote_margin}")
        col15.write(f"{hip2_vote_margin}")

        col16, col17, col18 = st.columns(3)
        col16.write("**Quorum Met?**")
        col17.write(f"{hip1_quorum}")
        col18.write(f"{hip2_quorum}")

        col19, col20, col21 = st.columns(3)
        col19.write("**Total veHNT Cast**")
        col20.write(f"{hip1_vehnt_cast:,.2f}")
        col21.write(f"{hip2_vehnt_cast:,.2f}")


def display_two_hip_comparison_concentration(hip1_selection, hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100, hip2_selection, hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100):
        top_n_data = {hip1_selection: [hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100], hip2_selection: [hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100]}
        top_comparison = pd.DataFrame(data=top_n_data, index=["Top 5", "Top 10", "Top 20", "Top 50", "Top 100"])
        st.table(top_comparison, border='horizontal')
        

        fig = px.bar(top_comparison, x=top_comparison.index, y=[hip1_selection, hip2_selection], text_auto=True, barmode="group", labels= {
            "x": "Top N",
            "value": "Concentration",
            "variable": "HIP"
        })

        fig.update_layout(
            xaxis_title = "Top N",
            yaxis_title = "Concentration (%)",
            legend_title = "HIP"
        )
        st.plotly_chart(fig)

def display__comparison_decentralization_metrics(hip1_selection, hip1_nakamoto, hip1_nm_interpretation, hip1_gini, hip1_gini_interpretation, hip2_selection, hip2_nakamoto, hip2_nm_interpretation, hip2_gini, hip2_gini_interpretation):
    with st.container(border=True):
        col1, col2, col3 = st.columns(3)
        col2.write(f"**{hip1_selection}**")
        col3.write(f"**{hip2_selection}**")

        col4, col5, col6 = st.columns(3)
        col4.write("**Nakamoto Coefficient**")
        col5.write(f"**{hip1_nakamoto}**")
        col6. write(f"**{hip2_nakamoto}**")

        col7, col8, col9 = st.columns(3)
        col7.write("**Gini Coefficient**")
        col8.write(f"**{hip1_gini:.2f}%**")
        col9.write(f"**{hip2_gini:.2f}%**")

        st.write("")
        st.write("")

        if hip1_nakamoto < hip2_nakamoto:
            string1 = "HIP 1 has a lower Nakamoto coefficient than HIP 2, meaning it requires fewer participants to reach the threshold of voting power and therefore has greater voting power concentration. "
        elif hip1_nakamoto > hip2_nakamoto:
            string1 = "HIP 2 has a lower Nakamoto coefficient than HIP 1, meaning it requires fewer participants to reach the threshold of voting power and therefore has greater voting power concentration. "
        else:
            string1 = "Both HIPs have the same Nakamoto coefficient, indicating an equal level of concentration in terms of the number of participants needed to reach the voting threshold. "

        if hip1_gini < hip2_gini:
            string2 = "HIP 1 has a lower Gini coefficient than HIP 2, indicating a more equal distribution of voting power."
        elif hip1_gini > hip2_gini:
            string2 = "HIP 2 has a lower Gini coefficient than HIP 1, indicating a more equal distribution of voting power."
        else:
            string2 = "Both HIPs have the same Gini coefficient, indicating an equal distribution of voting power."

        # Display interpretation
        st.write(string1 + string2)


def display_avg_vote_margin_over_time(monthly_averages):
    monthly_averages.index = pd.to_datetime(
    monthly_averages.index.astype(str))
    fig = px.line(monthly_averages, x=monthly_averages.index, y=monthly_averages.values, labels= {
        "x": "Year",
        "y": "Average 'Yes' Votes (%)"
    })
    st.plotly_chart(fig)
    st.caption("A visual representation of how the average percentage of 'Yes' votes changes over time")
    st.write("")
    st.write("")