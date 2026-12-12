# AI Usage Documentation

## Overview
Artificial intelligence (AI) was used to aid the development of this application. Specifically, AI assisted with debugging, problem solving, and recommendations for improval. AI-generated content and suggestions were reveiwed and adapted to meet the needs of the application.

## AI Tools Used:
- ChatGPT: Used for programming assistance, debugging, code explanations, and documentation support.
    - Version: GPT-6

- Gemini: Used for project improval recommendations, specifically feature and metric recommendations.
    - Version: Gemini 4 Hydrogen

## AI Interaction Logs:
```
- AI Tool: 
ChatGPT, Version GPT-6

- Prompt: 
"2026-12-09 04:49:13.733 Serialization of dataframe to Arrow table was unsuccessful. Applying automatic fixes for column types to make the dataframe Arrow-compatible.
Traceback (most recent call last):
  File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/streamlit/dataframe_util.py", line 967, in convert_pandas_df_to_arrow_table
    return pa.Table.from_pandas(df, preserve_index=preserve_index)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "pyarrow/table.pxi", line 4777, in pyarrow.lib.Table.from_pandas
  File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/pyarrow/pandas_compat.py", line 658, in dataframe_to_arrays
    arrays = [convert_column(c, f)
              ~~~~~~~~~~~~~~^^^^^^
  File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/pyarrow/pandas_compat.py", line 643, in convert_column
    raise e
  File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/pyarrow/pandas_compat.py", line 637, in convert_column
    result = pa.array(col, type=type_, from_pandas=True, safe=safe)
  File "pyarrow/array.pxi", line 414, in pyarrow.lib.array
    result = _ndarray_to_array(values, mask, type, c_from_pandas, safe,
  File "pyarrow/array.pxi", line 97, in pyarrow.lib._ndarray_to_array
    check_status(NdarrayToArrow(pool, values, mask, from_pandas,
  File "pyarrow/error.pxi", line 92, in pyarrow.lib.check_status
pyarrow.lib.ArrowTypeError: ("Expected bytes, got a 'numpy.float64' object", 'Conversion failed for column HIP 98 with type object')

[CODE]"

- AI Response Summary: 
"The key part of the error is:

ArrowTypeError: ("Expected bytes, got a 'numpy.float64' object",
'Conversion failed for column HIP 98 with type object')

This means Streamlit is trying to display a column containing mixed data types (strings and numbers).

Why this is happening
In your governance comparison, you have:
python
hips_data = {
    f"{hip1_selection}": [
        hip1_vote_date,
        hip1_outcome,
        hip1_category,
        hip1_vote_margin,
        hip1_quorum,
        hip1_vehnt_cast
    ],
    ...
}
These values have different types:
hip1_vote_date: possibly a string or date.
hip1_outcome: string.
hip1_category: string.
hip1_vote_margin: float.
hip1_quorum: string.
hip1_vehnt_cast: float.
When you create the DataFrame, pandas stores each HIP as a column containing mixed types."
```
```
- AI Tool: 
ChatGPT, Version GPT-6

- Prompt:
"IndexError: single positional indexer is out-of-bounds
Traceback:
File "/Users/tierrapham/Desktop/MI 250/token-voting-power-analysis/data-analysis.py", line 46, in <module>
    display_two_hip_comparison(hip1, wallet_data_1, hip2, wallet_data_2)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "/Users/tierrapham/Desktop/MI 250/token-voting-power-analysis/interface.py", line 183, in display_two_hip_comparison
    hip1_vote_date = hip1["date"].iloc[0]
                     ~~~~~~~~~~~~~~~~~^^^
File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/pandas/core/indexing.py", line 1342, in __getitem__
    return self._getitem_axis(maybe_callable, axis=axis)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/pandas/core/indexing.py", line 2432, in _getitem_axis
    self._validate_integer(key, axis)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
File "/Library/Frameworks/Python.framework/Versions/3.15/lib/python3.15/site-packages/pandas/core/indexing.py", line 2365, in _validate_integer
    raise IndexError("single positional indexer is out-of-bounds")

[CODE]"

- AI Response Summary:
"This error means that hip1 is an empty DataFrame. In other words, Python cannot retrieve the first row using .iloc[0] because no rows were found. I suspect the issue is in your get_hip_comparison_files() function.

1. Check your filtering
You currently have:

hip1_num = hip1_selection.replace("HIP ", "")
hip2_num = hip2_selection.replace("HIP ", "")
hip1 = hip_files.loc[hip_files["HIP #"] == hip1_num]
hip2 = hip_files.loc[hip_files["HIP #"] == hip2_num]

The likely problem is that hip_files["HIP #"] and hip1_num have different data types.

For example:
hip1_num might be the string "98".
hip_files["HIP #"] might contain the integer 98.
Python considers these different:
98 == "98"  # False
Therefore, your filtering returns an empty DataFrame."
```
```
- AI Tool: 
ChatGPT, Version GPT-6

- Prompt:
" [CODE]

TypeError: cannot unpack non-iterable NoneType object
Traceback:
File "/Users/tierrapham/Desktop/MI 250/token-voting-power-analysis/data-analysis.py", line 25, in <module>
    nakamoto, nm_interpretation = nakamoto_coefficient(df)"

- AI Response Summary:
The error:

TypeError: cannot unpack non-iterable NoneType object

means Python is trying to unpack two values from your function, but the function is returning None. Your return nakamoto, interpretation is correct, so the likely issue is that the version of the function actually being executed doesn't reach that return statement (for example, an older or differently defined version is being imported)."
```
```
- AI Tool: 
Gemini, Version Gemini 4 Hydrogen

- Prompt:
"What are relevant metrics in voting power analysis? I am making a token voting data analyzer."

- AI Response Summary:
"When building a token voting data analyzer, raw token balances often tell a misleading story about who actually controls a protocol. Because of quorum requirements, delegation, and voter apathy, a wallet holding 5% of the supply might wield 40% of the effective voting power.
To give users a complete picture of governance health and decentralization, organize your analyzer's metrics into four core categories: Distribution, Game-Theoretic Power, Delegation & Turnout, and Behavioral Dynamics.

1. Distribution & Concentration Metrics

These metrics measure how unevenly tokens (or delegated voting weights) are spread across addresses at a given snapshot.

Nakamoto Coefficient: The minimum number of independent entities required to collude to pass a proposal (typically >50% of active voting power) or block one. Higher = more decentralized.

Gini Coefficient: A standard statistical measure of inequality ranging from 0 (everyone has identical voting weight) to 1 (one address holds everything). While widely understood, it can be overly sensitive to "dust" wallets holding fractions of a token, so it is best paired with top-holder metrics.

Herfindahl-Hirschman Index (HHI): Calculated by squaring the voting power percentage of each participant and summing the resulting numbers (si2). It heavily weights large whales, making it ideal for spotting oligopolies.
Rule of thumb: Below 1,500 indicates a competitive/decentralized distribution; 1,500–2,500 is moderately concentrated; above 2,500 is highly concentrated.

Top-N Share: The percentage of total voting power controlled by the top 1, 5, 10, and 50 addresses."
```
```
- AI Tool: 
ChatGPT, Version GPT-6

- Prompt:
"How do I make my horizontal stacked bar chart look more like a progress bar:
[CODE]"

- AI Response Summary:
"Your current code is correct in its overall approach! I would add a few layout settings to make it look more like a progress bar.
python
fig.update_layout(
    barmode='stack',
    height=120,
    showlegend=True,
    xaxis=dict(visible=False, range=[0, 100]),
    yaxis=dict(visible=False),
    margin=dict(l=10, r=10, t=10, b=30),
    legend=dict(
        orientation='h',
        x=0.5,
        xanchor='center',
        y=-0.3
    )
)"
```
```
- AI Tool: 
ChatGPT, Version GPT-6

- Prompt:
"Is this the right start:
[CODE]"

- AI Response Summary:
"Yes! You're on the right track. You're setting up the Gini coefficient calculation by sorting voting power and then calculating a weighted sum.

There are a couple of things to adjust, though.

1. What you're doing correctly

- def gini_coefficient(hip_file):
    hip_file = hip_file.sort_values(by="Vote Power", ascending=False)


    total_voting_weight = hip_file["Vote Power"].sum()
Sorting puts wallets in order of voting power.
total_voting_weight calculates the total voting power across all wallets.
Both are correct.

- Your loop
You currently have:
python
total = 0
for i in range(1, len(hip_file["Vote Power"])):
    total = total + (i * hip_file["Vote Power"].iloc[i])

2. This is where I'd make an adjustment.
- The standard formula assumes the values are sorted in ascending order, not descending.
- Python indexing starts at 0, so your loop's index and mathematical rank need to be adjusted."
```
```
- AI Tool:
ChatGPT, Version GPT-6

- Prompt:
"The top 5, 10, 20, 50, and 100 do not match if the user selects to analyze one HIP for the top n analysis and the same HIP as one of the two for comparison.
[CODE]"

- AI Response Summary:
"I can see why this is happening, and I think the issue is in how your Vote Power column is being processed in analysis.py, rather than in how you load the two HIP datasets. Your project has two separate workflows for calculating voting power concentration:

Individual HIP analysis: Loads the selected HIP through load_selected_data() and calculates the top 5, 10, 20, 50, and 100 wallet concentrations.

HIP comparison: Loads the two selected HIP CSV files independently through get_hip_comparison_files() and calculates the same five metrics.

Although both workflows are intended to use the same data, there is an important difference in how the data gets processed.

How I would fix it
I recommend making both functions process voting power in exactly the same way and adding df = df.copy() so the function doesn't modify the original DataFrame."
```
```
- AI Tool:
ChatGPT, Version GPT-6

- Prompt:
"If I want to look at data by month, what pandas method or feature can I use?"

- AI Response Summary:
"In pandas, you can use resample() or groupby() to analyze data by month.
...
Group by year and month:

If your data spans multiple years, this is often better:

monthly_data = df.groupby(df['Date'].dt.to_period('M'))['Sales'].sum()"
```