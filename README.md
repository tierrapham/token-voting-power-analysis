# Helium Governance Analyzer

## Author: Tierra Parham

### Overview:
The Helium Governance Analyzer is an interactive data analysis application designed to explore Helium Improvement Proposals (HIPs) and evaluate voting power distribution, voting participation, and decentralization.

The application was developed using Python, Pandas, Streamlit, and Plotly to transform historical HIP governance and token-voting data into statistical insights and interactive visualizations. 

The application consists of three main components:

- **Helium Governance Dashboard**: Provides an overview of HIP governance activity, visualizes historical voting margin trends, and examines proposal outcomes across different topic categories.
- **HIP Analyzer**: Allows users to investigate individual proposals, identify voting power concentration among the largest wallets, and evaluate the Nakamoto and Gini coefficients for inequality of voting power distribution. 
- **HIP Comparison**: Enables users to select two HIP proposals and compare their governance information.

### Project Architecture and Code Organization
The application separates data management, statistical analysis, user interface development, and application execution into individual Python files and pages. This was done to improve the organization, readability, and reusability of the code while all files work together to produce a cohesive application.

The project is organized into the following components:

- **hip_data.py**: Handles reading, loading, cleaning, and filtering datasets.
- **analysis.py**: Performs statistical calculations and data analysis.
- **interface.py**: Contains Streamlit functions that display the application's information and interactive elements.
- **Helium_Governance_Analyzer.py**: Executes the main governance dashboard.
- **1_HIP_Analyzer.py**: Executes the individual HIP analysis page.
- **2_HIP_Comparison_Tool.py**: Executes the HIP comparison page.

![Flow chart](images/Helium_Governance_Analyzer_Workflow.jpg)

### Concepts and Technical Skills Demonstrated

This project provided an opportunity to demonstrate the mastery of Python programming, statistical analysis, and software development using real-world datasets. It involved utilizing Pandas to clean and organize data, Streamlit to develop a user interface, and Plotly to create interactive charts to allow the user to view the complex datasets in a more accessible way to easily view trends and patterns. Additionally, the project demonstrated proficiency in modular programming to simplify debugging and testing, while making code easier to read and reuse.

Proficiency in statistical analysis is demonstrated through the calculation of voting power metrics, the Nakamoto coefficient, and the Gini coefficient to investigate the distribution and inequality of voting power.

### Installation Instructions:
In order to run the program, the following third-party libraries will need to be installed:
- Streamlit
- Pandas
- Plotly

Follow these steps to download and run the application locally:
1. **Clone the repository**:
    - ```git clone [repository url]```
2. **Navigate to repository directory**:
    - ```cd [project directory location]```
3. **Install the required libraries**:
    -  macOS: ```python3 -m pip install -r requirements.txt```
    - Windows: ```python -m pip install -r requirements.txt```

Ensure the main governance CSV file and hip_records directory containing the individual wallet voting CSV files are present in the directory.

### Run and Usage Instructions:
1. **Launch the Governance Dashboard**:
    - macOS: ```python3 -m streamlit run Helium_Governance_Analyzer.py```
    - Windows: ```python -m streamlit run Helium_Governance_Analyzer.py```
2. **Launch the Individual HIP Analyzer**:
    - macOS: ```python3 -m streamlit run 1_HIP_Analyzer.py```
    - Windows: ```python -m streamlit run 1_HIP_Analyzer.py```
3. **Launch the HIP Comparison Tool**:
    - macOS: ```python3 -m streamlit run 2_HIP_Comparison_Tool.py```
    - Windows: ```python -m streamlit run 2_HIP_Comparison_Tool.py```

Streamlit will provide a local URL where you can access the interactive dashboard in your web browser.