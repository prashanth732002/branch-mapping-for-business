import streamlit as st
import pandas as pd
from io import BytesIO

st.title("Branch Role Mapping Processor")

st.markdown("""
Upload your Excel file, and this tool will extract Branch, Branch ID, District, and 
role mappings (AM, DM, RM) into a clean stacked format.
""")

uploaded_file = st.file_uploader("Upload Excel file", type=["xlsx"])

if uploaded_file:
    # Load Excel
    df = pd.read_excel(uploaded_file)

    # Define role mappings
    roles = {
        "AM": "AM Emp ID",
        "DM": "DM Emp ID",
        "RM": "RM Emp ID"
    }

    # Prepare list for role-wise DataFrames
    role_data = []
    for role, emp_col in roles.items():
        if role in df.columns and emp_col in df.columns:
            temp_df = df[["Branch", "Branch ID", "District", role, emp_col]].copy()
            temp_df["Role"] = role
            temp_df.rename(columns={role: "Employee Name", emp_col: "Employee ID"}, inplace=True)
            role_data.append(temp_df)

    # Combine all roles
    if role_data:
        final_df = pd.concat(role_data, ignore_index=True)
        st.success("✅ Data processed successfully!")

        # Show data in UI
        st.dataframe(final_df)

        # Download as Excel
        output = BytesIO()
        with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
            final_df.to_excel(writer, index=False, sheet_name="Mapping")
        output.seek(0)

        st.download_button(
            label="📥 Download Processed File",
            data=output,
            file_name="processed_mapping.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    else:
        st.error("⚠️ Required columns not found in the uploaded file!")
