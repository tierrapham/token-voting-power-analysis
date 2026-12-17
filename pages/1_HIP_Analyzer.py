from hip_data import *
from analysis import *
from interface import *


# Define the main function responsible for controlling the execution and overall workflow for the individual HIP Analyzer page
def main():
    ''' Runs the individual HIP Analyzer page by getting the user's HIP selection, loading the selcted HIP wallet voting dataset, getting the user's top wallet number selection, calculating the voting power percentage held by top wallet groups (top 5, 10, 20, 50, 100), calulating the Nakamoto and Gini coefficients, and displaying dashboards and charts.
    
    Args:
        None.

    Returns:
        None.
    '''

    # Retrieves the dictionary containing the file paths for the available HIP voting data.
    wallet_data_paths = get_files()

    # Displays the HIP selection feature and retrieves the HIP chosen by the user.
    top_n_hip_selection = get_user_selection()

    # Loads the wallet voting data corresponding to the selected HIP proposal.
    selected_hip_df = load_selected_data(wallet_data_paths, top_n_hip_selection)

    # Creates a number input feature allowing the user to select how many of the highest voting power wallets to analyze.
    top_n = st.number_input("Select the number N of top wallets to display:", 1, len(selected_hip_df))

    # Identifies the top N wallets with the highest voting power and calculates their combined percentage of total voting power.
    top_n_df, top_percent = top_n_voting_power (selected_hip_df, top_n)

    # Displays the selected top N wallets and their combined percentage of total voting power.
    display_results(top_n, top_n_df, top_percent)

    # Calculates the percentage of total voting power held by the top 5, 10, 20, 50 and 100 wallets.
    top_5, top_10, top_20, top_50, top_100 = voting_power_concentration(selected_hip_df)

    # Displays the voting power concentration metrics for the selected HIP proposal.
    display_vote_power_concentration(top_n_hip_selection, top_5, top_10, top_20, top_50, top_100)

    # Creates a bar chart to show the voting power concentration among the top 5, 10, 20, 50 and 100 wallets.
    voting_power_distribution_bar_chart(top_5, top_10, top_20, top_50, top_100)

    # Calculates the Nakamoto coefficient and its qualitative interpretation to measure voting power concentration.
    nakamoto, nm_interpretation = nakamoto_coefficient(selected_hip_df)

    # Calculates the Gini coefficient and its qualitative interpretation to measure inequality in voting power distribution.
    gini, gini_interpretation = gini_coefficient(selected_hip_df)

    # Displays the decentralization metrics and their corresponding interpretations.
    display_decentralization_metrics(nakamoto, nm_interpretation, gini, gini_interpretation)


# Check whether this Python file is being executed directly rather than being imported as a module
if __name__ == "__main__":

   # Execute the main function to start the application
    main()