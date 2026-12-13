from hip_data import *
from analysis import *
from interface import *


def main():
    # Displays the introductory message for the HIP governance dashboard.
    display_intro_message()

    # Retrieves the dictionary containing the file paths for available HIP voting data.
    wallet_data_paths = get_files()

    # Loads the main HIP proposal dataset.
    hip_df = load_hip_data()

    # Filters the main dataset to include only HIP proposals with available wallet voting data.
    filtered_hip_df_wallet = get_wallet_hip_data(hip_df)

    # Calculates the key governance metrics for proposals with available wallet voting data.
    hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast = hip_dashboard_metrics(filtered_hip_df_wallet) 

    # Calculates the average voting margin for each month using the full HIP dataset.
    monthly_averages = avg_vote_margin_over_time (hip_df)

    # Displays the main HIP governance dashboard and its calculated metrics.
    display_hip_dashboard(hip_total, passed_hips, rejected_hips, withdrawn_hips, approval_rate, rejection_rate, withdrawal_rate, quorum_success_rate, avg_vote_margin, total_vehnt_cast, avg_vehnt_cast)

    # Displays the monthly average voting margin over time.
    display_avg_vote_margin_over_time(monthly_averages)

    # Categorizes HIP voting outcomes according to their topic categories.
    topic_categories_df = governance_by_topic_category (filtered_hip_df_wallet)

    # Displays the HIP voting outcome breakdown for each topic category.
    display_governance_by_topic_category(topic_categories_df)


if __name__ == "__main__":
    main()