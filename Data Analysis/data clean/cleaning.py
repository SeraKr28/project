import streamlit as st
import pandas as pd
from io import StringIO

def clean_data(df, options):
    # Drop rows with missing values
    if options.get('drop_missing'):
        df = df.dropna()

    # Drop duplicate rows
    if options.get('drop_duplicates'):
        df = df.drop_duplicates()

    # Convert to lowercase
    if options.get('lowercase_text'):
        df = df.apply(lambda x: x.str.lower() if x.dtype == "object" else x)

    # Remove extra spaces
    if options.get('trim_spaces'):
        df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

    # Correct data types
    if options.get('correct_dtypes'):
        for col in df.columns:
            # Example: Convert to datetime if possible
            if df[col].dtype == "object":
                df[col] = pd.to_datetime(df[col], errors='ignore')

    # Handle negative prices
    if options.get('handle_negative_prices') and 'price' in df.columns:
        df['price'] = df['price'].apply(lambda x: x if x > 0 else None)

    return df

def merge_data(dfs, merge_option, primary_key=None):
    if len(dfs) == 0:
        return None
    elif len(dfs) == 1:
        return dfs[0]

    merged_df = dfs[0]
    for df in dfs[1:]:
        if merge_option in ["Merge on primary key", "Left join", "Right join", "Outer join"]:
            if primary_key:
                how = 'inner' if merge_option == "Merge on primary key" else merge_option.split()[0].lower()
                merged_df = pd.merge(merged_df, df, on=primary_key, how=how)
            else:
                st.warning("Primary key not selected. Concatenating instead.")
                merged_df = pd.concat([merged_df, df], axis=0)
        else:
            merged_df = pd.concat([merged_df, df], axis=0)

    return merged_df

def main():
    st.title("E-commerce CSV File Cleaner and Merger")

    # File upload
    uploaded_files = st.file_uploader("Choose CSV files", type="csv", accept_multiple_files=True)

    if uploaded_files:
        dfs = []
        file_names = []

        for uploaded_file in uploaded_files:
            df = pd.read_csv(uploaded_file)
            dfs.append(df)
            file_names.append(uploaded_file.name)

        st.sidebar.header("Cleaning Options")
        drop_missing = st.sidebar.checkbox("Drop missing values", True)
        drop_duplicates = st.sidebar.checkbox("Drop duplicates", True)
        lowercase_text = st.sidebar.checkbox("Convert text to lowercase", False)
        trim_spaces = st.sidebar.checkbox("Trim spaces from text", True)
        correct_dtypes = st.sidebar.checkbox("Correct data types", True)
        handle_negative_prices = st.sidebar.checkbox("Handle negative prices", True)

        cleaning_options = {
            'drop_missing': drop_missing,
            'drop_duplicates': drop_duplicates,
            'lowercase_text': lowercase_text,
            'trim_spaces': trim_spaces,
            'correct_dtypes': correct_dtypes,
            'handle_negative_prices': handle_negative_prices
        }

        cleaned_dfs = []
        for i, df in enumerate(dfs):
            cleaned_df = clean_data(df, cleaning_options)
            cleaned_dfs.append(cleaned_df)
            st.write(f"Cleaned File Preview: {file_names[i]}")
            st.write(cleaned_df.head())

        if len(cleaned_dfs) > 1:
            st.sidebar.header("Merging Options")
            merge_option = st.sidebar.radio("Choose merge option:",
                ("Merge on primary key", "Left join", "Right join", "Outer join", "Concatenate"))

            if merge_option != "Concatenate":
                # Get common columns for primary key selection
                common_columns = set(cleaned_dfs[0].columns)
                for df in cleaned_dfs[1:]:
                    common_columns.intersection_update(df.columns)
                common_columns = list(common_columns)

                if common_columns:
                    primary_key = st.sidebar.selectbox("Select the primary key column:", common_columns)
                else:
                    st.sidebar.warning("No common columns found for primary key. Using concatenation.")
                    primary_key = None
            else:
                primary_key = None

            merged_df = merge_data(cleaned_dfs, merge_option, primary_key)

            st.write("Merged Data Preview:")
            st.write(merged_df.head())

            st.download_button(
                label="Download merged data as CSV",
                data=merged_df.to_csv(index=False).encode('utf-8'),
                file_name='merged_file.csv',
                mime='text/csv',
            )

        for i, cleaned_df in enumerate(cleaned_dfs):
            st.download_button(
                label=f"Download cleaned data as CSV for {file_names[i]}",
                data=cleaned_df.to_csv(index=False).encode('utf-8'),
                file_name=f'cleaned_file_{i+1}.csv',
                mime='text/csv',
                key=f'download_{i}'
            )

if __name__ == "__main__":
    main()
