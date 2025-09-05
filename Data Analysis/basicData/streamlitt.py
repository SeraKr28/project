import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title('Data Analysis with Streamlit')
st.write("This is a simple Streamlit app for data analysis.")

# Load data
st.file_uploader = st.file_uploader("Upload a CSV file", type=["csv"])
if st.file_uploader is not None:
    data = pd.read_csv(st.file_uploader)
    st.write("Data Preview:")
    st.dataframe(data.head())

    # Show basic statistics
    if st.checkbox("Show Basic Statistics"):
        st.write(data.describe())

    # Select columns for analysis
    columns = data.columns.tolist()
    x_axis = st.selectbox("Select X-axis column", columns)
    y_axis = st.selectbox("Select Y-axis column", columns)

    # Plotting
    if st.button("Plot Data"):
        plt.figure(figsize=(10, 6))
        sns.scatterplot(data=data, x=x_axis, y=y_axis)
        plt.title(f'Scatter plot of {y_axis} vs {x_axis}')
        st.pyplot(plt)