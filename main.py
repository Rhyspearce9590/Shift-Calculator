import streamlit as st

def calculate_pay(hourly_rate, gross_hours, unpaid_break_hours, shift_allowance=0.0):
    net_hours = gross_hours - unpaid_break_hours
    standard_limit = 40.0
    effective_rate = hourly_rate + shift_allowance

    if net_hours > standard_limit:
        regular_pay = standard_limit * effective_rate
        overtime_hours = net_hours - standard_limit
        overtime_pay = overtime_hours * (effective_rate * 1.5)
        total_pay = regular_pay + overtime_pay
        return net_hours, regular_pay, overtime_pay, total_pay
    else:
        regular_pay = net_hours * effective_rate
        overtime_pay = 0.0
        total_pay = regular_pay
        return net_hours, regular_pay, overtime_pay, total_pay

st.title("Shift & Overtime Pay Calculator")
st.write("Manage your shifts, account for unpaid breaks, and calculate overtime and premiums instantly.")

st.sidebar.header("Shift Settings")
hourly_rate = st.sidebar.number_input("Base Hourly rate (£)", min_value=0.0, value=15.00, step=0.50, format="%.2f")
gross_hours = st.sidebar.number_input("Total Gross Clocked Hours", min_value=0.0, value=45.5, step=0.5)
unpaid_breaks = st.sidebar.number_input("Total Unpaid Break Hours", min_value=0.0, value=2.5, step=0.25)
shift_allowance = st.sidebar.number_input("Shift Premium / Allowance (£/hr)", min_value=0.0, value=2.00, step=0.25, format="%.2f")

net_hrs, reg_pay, ot_pay, total_pay = calculate_pay(hourly_rate, gross_hours, unpaid_breaks, shift_allowance)

st.subheader("Weekly Pay Breakdown")

col1, col2 = st.columns(2)
with col1:
    st.metric(label="Net Paid Hours", value=f"{net_hrs:.2f} hrs")
    st.metric(label="Regular Pay", value=f"£{reg_pay:.2f}")
with col2:
    st.metric(label="Overtime Pay (1.5x)", value=f"{ot_pay:.2f}")
    st.metric(label="Effective Rate (Base + Allowance)", value=f"£{(hourly_rate + shift_allowance):.2f}/hr")

st.markdown("---")

# Final Highlight Metric

st.metric(label="Total Estimated Weekly Pay", value=f"£{total_pay:.2f}")