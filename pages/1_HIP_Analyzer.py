from hip_data import *
from analysis import *
from interface import *

wallet_data_paths = get_files()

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