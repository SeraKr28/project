import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from openai import OpenAI
import io
import re


st.write('# Data Analysis with Streamlit Application')

delimiters = [';', ',', '|', '\t']
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])
data=None
if uploaded_file is not None:
    for delim in delimiters:
        try:
            uploaded_file.seek(0)  # Reset file pointer to the beginning
            data = pd.read_csv(uploaded_file, encoding='latin1', delimiter=delim)
            if len(data.columns) > 0:
                break
        except Exception:
            continue
    num_rows = st.number_input('Number of rows to display', min_value=1, max_value=len(data), value=10, step=1)

    col1, col2 = st.columns(2)
    with col1:
        sci_format= st.button('Scientific Format')
    with col2:
        float_format = st.button('Float Format (2 Decimals)')


    if sci_format:
        formatted_df = data.head(num_rows).applymap(lambda x: f"{x: .2e}" if isinstance(x, (int, float)) else x)
    elif float_format:
        formatted_df = data.head(num_rows).applymap(lambda x: f"{x: .2f}" if isinstance(x, (int, float)) else x)
    else:
        formatted_df = data.head(num_rows)


    st.dataframe(formatted_df.head(num_rows))
else:
    st.warning("Please upload a CSV file to display data.")


if st.button('Ask AI to generate 3 Charts'):
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

    csv_buffer = io.StringIO()
    data.to_csv(csv_buffer, index=False)
    csv_string = csv_buffer.getvalue()

        # Ask GPT for chart instructions
    prompt = f"""You're a data analyst. Based on the following CSV data, suggest and describe 3 specific charts with Python matplotlib/seaborn code to generate them directly from this dataframe named 'data'. Do not include any text except valid executable code. Return only pure Python code without markdown formatting
        
{csv_string[:3000]}"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You're a Python data analyst. Output only valid Python code using data, matplotlib, or seaborn."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=800
    )

        # Execute returned Python code
    import re

# ai_code is the raw response string from GPT
    ai_code = response.choices[0].message.content
    st.subheader("📝 AI-generated Code:")
    st.code(ai_code, language='python')

# Remove all markdown code fences anywhere in the text
    ai_code = re.sub(r"```[\w]*\n?", "", ai_code)

# Strip leading/trailing whitespace
    ai_code = ai_code.strip()

    st.subheader("🔍 AI-generated Charts:")
    #st.code(ai_code, language='python')
    try:
        exec(ai_code)
        fig_nums = plt.get_fignums()  # List of figure numbers

        for num in fig_nums:
            fig = plt.figure(num)
            st.pyplot(fig)
    except Exception as e:
        st.error(f"❌Error executing AI-generated code: {e}")



