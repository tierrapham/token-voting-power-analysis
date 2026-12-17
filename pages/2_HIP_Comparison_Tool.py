from hip_data import *
from analysis import *
from interface import *


# Define the main function responsible for controlling the execution and overall workflow for the HIP Comparison Tool page
def main():
    ''' Runs the HIP Comparison Tool page by loading and filtering the main HIP dataset to contain information only for the proposals for which wallet information can be obtained, getting user input for two HIPs to compare, locating the information for the two selected HIPs in the datasets, calculating key metrics, and displaying dashboards/tables/charts.
    
    Args:
        None.

    Returns:
        None.
    '''

    # Retrieves the dictionary containing the file paths for the available HIP voting data.
    wallet_data_paths = get_files()

    # Loads the main HIP proposal dataset.
    hip_df = load_hip_data()

    # Filters the main dataset to include only HIP proposals with available wallet voting data.
    filtered_hip_df_wallet = get_wallet_hip_data(hip_df)

    # Retrieves the governance information and wallet voting data for the two HIP proposals selected by the user.
    hip1_selection, hip1_gov_data, wallet_data_1, hip2_selection, hip2_gov_data, wallet_data_2 = get_hip_comparison_files(hip_df, wallet_data_paths)

    # Retrieves the governance metrics for the first selected HIP.
    hip1_vote_date, hip1_outcome, hip1_category, hip1_vote_margin, hip1_quorum, hip1_vehnt_cast = get_comparison_hip_governance_metrics(hip1_gov_data)

    # Retrieves the governance metrics for the second selected HIP.
    hip2_vote_date, hip2_outcome, hip2_category, hip2_vote_margin, hip2_quorum, hip2_vehnt_cast = get_comparison_hip_governance_metrics(hip2_gov_data)

    # Calculates the percentage of total voting power held by the top 5, 10, 20, 50 and 100 wallets for the first HIP.
    hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100 = voting_power_concentration(wallet_data_1)

    # Calculates the percentage of total voting power held by the top 5, 10, 20, 50 and 100 wallets for the second HIP.
    hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100 = voting_power_concentration(wallet_data_2)

    # Displays a comparison table showing the governance metrics of both selected HIP proposals.
    display_two_hip_comparison_table(hip1_selection, hip1_vote_date, hip1_outcome, hip1_category, hip1_vote_margin, hip1_quorum, hip1_vehnt_cast, hip2_selection, hip2_vote_date, hip2_outcome, hip2_category, hip2_vote_margin, hip2_quorum, hip2_vehnt_cast)

    # Displays a comparison of voting power concentration among the top 5, 10, 20, 50 and 100 wallets for both HIP proposals.
    display_two_hip_comparison_concentration(hip1_selection, hip1_top_5, hip1_top_10, hip1_top_20, hip1_top_50, hip1_top_100, hip2_selection, hip2_top_5, hip2_top_10, hip2_top_20, hip2_top_50, hip2_top_100)

    # Calculates the Nakamoto and Gini coefficients and their qualitative interpretations for the first HIP.
    hip1_nakamoto, hip1_nm_interpretation = nakamoto_coefficient(wallet_data_1)
    hip1_gini, hip1_gini_interpretation = gini_coefficient(wallet_data_1)

    # Calculates the Nakamoto and Gini coefficients and their qualitative interpretations for the second HIP.
    hip2_nakamoto, hip2_nm_interpretation = nakamoto_coefficient(wallet_data_2)
    hip2_gini, hip2_gini_interpretation = gini_coefficient(wallet_data_2)

    # Displays a comparison of the decentralization metrics for both HIP proposals.
    display_comparison_decentralization_metrics(hip1_selection, hip1_nakamoto, hip1_gini, hip2_selection, hip2_nakamoto, hip2_gini)


# Check whether this Python file is being executed directly rather than being imported as a module
if __name__ == "__main__":

   # Execute the main function to start the application
    main()