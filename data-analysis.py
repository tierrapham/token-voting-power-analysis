from hip_data import *
from analysis import *
from interface import *

display_intro_message()

wallet_data_paths = get_files()

hip_df = load_hip_data()

filtered_hip_df_wallet = get_wallet_hip_data(hip_df)

top_n_hip_selection = get_user_selection()

selected_hip_df = load_selected_data(wallet_data_paths, top_n_hip_selection)

top_n = st.number_input("Select the number N of top wallets to display:", 1, len(selected_hip_df)) # Creates a number input feature to allow the user to determine the top N wallets for their chosen proposal they wish to analyze

top_n_df, top_percent = top_n_voting_power (selected_hip_df, top_n)

display_results(top_n, top_n_df, top_percent)

top_5, top_10, top_20, top_50, top_100 = voting_power_concentration(selected_hip_df)

display_vote_power_concentration(top_n_hip_selection, top_5, top_10, top_20, top_50, top_100)

voting_power_distribution_bar_chart(top_5, top_10, top_20, top_50, top_100)

nakamoto, nm_interpretation = nakamoto_coefficient(selected_hip_df)
gini, gini_interpretation = gini_coefficient(selected_hip_df)

display_decentralization_metrics(nakamoto, nm_interpretation, gini, gini_interpretation)

hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, met_quorum_hips, not_met_quorum_hips, quorum_success_rate, avg_vote_margin, median_vote_margin, total_vehnt_cast, avg_vehnt_cast = hip_dashboard_metrics(filtered_hip_df_wallet) 

monthly_averages = avg_vote_margin_over_time (hip_df)

display_hip_dashboard(hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast)

display_avg_vote_margin_over_time(monthly_averages)

topic_categories_df = governance_by_topic_category (filtered_hip_df_wallet)

display_governance_by_topic_category(topic_categories_df)

hip1_selection, hip1_gov_data, wallet_data_1, hip2_selection, hip2_gov_data, wallet_data_2 = get_hip_comparison_files(hip_df, wallet_data_paths)

hip1_vote_date, hip1_outcome, hip1_category, hip1_vote_margin, hip1_quorum, hip1_vehnt_cast = get_comparison_hip_governance_metrics(hip1_gov_data)

hip2_vote_date, hip2_outcome, hip2_category, hip2_vote_margin, hip2_quorum, hip2_vehnt_cast = get_comparison_hip_governance_metrics(hip2_gov_data)

hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100 = voting_power_concentration(wallet_data_1)

hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100 = voting_power_concentration(wallet_data_2)

display_two_hip_comparison_table(hip1_selection, hip1_vote_date, hip1_outcome, hip1_category, hip1_vote_margin, hip1_quorum, hip1_vehnt_cast, hip2_selection, hip2_vote_date, hip2_outcome, hip2_category, hip2_vote_margin, hip2_quorum, hip2_vehnt_cast)

display_two_hip_comparison_concentration(hip1_selection, hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100, hip2_selection, hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100)

hip1_nakamoto, hip1_nm_interpretation = nakamoto_coefficient(wallet_data_1)
hip1_gini, hip1_gini_interpretation = gini_coefficient(wallet_data_1)

hip2_nakamoto, hip2_nm_interpretation = nakamoto_coefficient(wallet_data_2)
hip2_gini, hip2_gini_interpretation = gini_coefficient(wallet_data_2)

display__comparison_decentralization_metrics(hip1_selection, hip1_nakamoto, hip1_nm_interpretation, hip1_gini, hip1_gini_interpretation, hip2_selection, hip2_nakamoto, hip2_nm_interpretation, hip2_gini, hip2_gini_interpretation)