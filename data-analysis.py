from hip_data import *
from analysis import *
from interface import *

display_intro_message()

wallet_files = get_files()

orig_hip_df = load_hip_data()

hip_df = clean_hip_data(orig_hip_df)

wallet_hip_data = get_wallet_hip_data(hip_df)

hip_selection = get_user_selection()

df = load_selected_data(wallet_files, hip_selection)

top_n = st.number_input("Select the number N of top wallets to display:", 1, len(df)) # Creates a number input feature to allow the user to determine the top N wallets for their chosen proposal they wish to analyze

df, top_n_df, top_percent = top_n_voting_power (df, top_n)

display_results(top_n, top_n_df, top_percent)

top_5, top_10, top_20, top_50, top_100 = voting_power_concentration(df)

display_vote_power_concentration(hip_selection, top_5, top_10, top_20, top_50, top_100)

voting_power_distribution_bar_chart(top_5, top_10, top_20, top_50, top_100)

hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, met_quorum_hips, not_met_quorum_hips, quorum_success_rate, avg_vote_margin, median_vote_margin, total_vehnt_cast, avg_vehnt_cast = hip_dashboard_metrics(wallet_hip_data) 

display_hip_dashboard(hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast)

topic_categories_df = governance_by_topic_category (wallet_hip_data)

display_governance_by_topic_category(topic_categories_df)

nakamoto, nm_interpretation = nakamoto_coefficient(df)
gini, gini_interpretation = gini_coefficient(df)

display_decentralization_metrics(nakamoto, nm_interpretation, gini, gini_interpretation)

hip1_selection, hip1_gov_data, wallet_data_1, hip2_selection, hip2_gov_data, wallet_data_2 = get_hip_comparison_files(hip_df, wallet_files)

display_two_hip_comparison(hip1_selection, hip1_gov_data, wallet_data_1, hip2_selection, hip2_gov_data, wallet_data_2)