from hip_data import *
from analysis import *
from interface import *

display_intro_message()

wallet_data_paths = get_files()

hip_df = load_hip_data()

filtered_hip_df_wallet = get_wallet_hip_data(hip_df)

hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, met_quorum_hips, not_met_quorum_hips, quorum_success_rate, avg_vote_margin, median_vote_margin, total_vehnt_cast, avg_vehnt_cast = hip_dashboard_metrics(filtered_hip_df_wallet) 

monthly_averages = avg_vote_margin_over_time (hip_df)

display_hip_dashboard(hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast)

display_avg_vote_margin_over_time(monthly_averages)

topic_categories_df = governance_by_topic_category (filtered_hip_df_wallet)

display_governance_by_topic_category(topic_categories_df)