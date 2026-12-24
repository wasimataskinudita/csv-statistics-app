import pandas as pd
import streamlit as st
import traceback
from read_and_empty import read_file
from read_and_empty import empty_file_check
from report_analysis import report_check

st.set_page_config("CSV File Viewer",
                  page_icon= "ℹ️",
                  layout= "wide")

def main():
    st.title("CSV File Viewer")
    uploaded_file = st.file_uploader("Upload your CSV File", 
                type = ["csv"])
    
    if uploaded_file is not None:
        try:
            df = read_file(uploaded_file)
            df = empty_file_check(df)
            st.success("File Uploaded Successfully.")
            st.dataframe(df.head())
            
            report_dict = report_check(df)
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Number of Rows", report_dict["number_of_rows"])
            with col2:
                st.metric("Total Number of Columns", report_dict["number_of_cols"])
            with col3:
                st.metric("Total Number of Missing Values", report_dict["missing_values"])
            with col4:
                st.metric("Total Number of Duplicate Rows", report_dict["duplicate_rows"])

        except Exception as e:
            st.error(f"Error Type: {type(e).__name__}")
            st.error(f"Something went wrong: {e}")
            with st.expander("See the exact error location"):
                st.code(traceback.format_exc(), language= "python")   
    
    else:
        st.info("Please upload a CSV file to begin the process.")
    pass


if __name__ == "__main__":
    main()