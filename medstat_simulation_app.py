
import streamlit as st
import pandas as pd
import numpy as np

df = pd.read_excel("MedStat - Fixed Income Strategy.xlsx", sheet_name="Sheet1", engine="openpyxl")

cost_data = df.iloc[18:22, 1:5].copy()
cost_data.columns = ["Year 0", "Year 1", "Year 2", "Year 3"]
cost_data.index = ["Fixed Rate", "Floating Rate", "Renewed Fixed", "Swap"]

scenarios = {
    "Stable Rates": [0.032, 0.032, 0.032],
    "Rising Rates": [0.032, 0.043, 0.053],
    "Falling Rates": [0.053, 0.043, 0.032],
    "Volatile Rates": [0.032, 0.050, 0.033]
}

st.title("MedStat Interest Rate Strategy Simulation")

st.sidebar.header("Simulation Controls")
scenario = st.sidebar.selectbox("Select Interest Rate Scenario", list(scenarios.keys()))
strategy = st.sidebar.radio("Choose Borrowing Strategy", ["Fixed Rate", "Floating Rate", "Renewed Fixed", "Swap"])

st.subheader("Selected Scenario: " + scenario)
sofr_rates = scenarios[scenario]
st.write(f"SOFR Rates (2023–2025): {sofr_rates}")

st.subheader("Cash Flow Summary")
cash_flows = cost_data.loc[strategy].values.astype(float)
cash_flow_series = [-cash_flows[0], cash_flows[1], cash_flows[2], cash_flows[3]]
st.write(f"Cash Flows: {cash_flow_series}")

try:
    irr = np.irr(cash_flow_series)
    st.metric("IRR", f"{irr:.2%}")
except:
    st.warning("IRR calculation failed due to invalid cash flows.")

total_cost = -sum(cash_flow_series[1:])
st.metric("Total Cost", f"${total_cost:,.0f}")

st.sidebar.header("Reflection Prompts")
reason = st.sidebar.text_area("Why did you choose this strategy?")
impact = st.sidebar.selectbox("How did the scenario affect your outcome?", [
    "Better in rising rates", "Worse in falling rates", "Stable outcome", "Highly sensitive to volatility"
])
change_strategy = st.sidebar.radio("Would you change your strategy?", ["Yes", "No"])
explanation = st.sidebar.text_area("Explain your decision")

st.subheader("Your Reflections")
st.write("**Strategy Justification:**", reason)
st.write("**Scenario Impact:**", impact)
st.write("**Strategy Change Decision:**", change_strategy)
st.write("**Explanation:**", explanation)
