import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="AI Data Dashboard", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data/sales_data.csv")

def get_llm_response(question, df_info):
    # Simulated AI responses for demo (no API key needed)
    question_lower = question.lower()
    
    if 'total sales' in question_lower or 'sum' in question_lower:
        return "result = df['sales'].sum()"
    elif 'top' in question_lower and 'product' in question_lower:
        return "result = df.groupby('product')['sales'].sum().sort_values(ascending=False).head(5)"
    elif 'average' in question_lower and 'region' in question_lower:
        return "result = df.groupby('region')['sales'].mean()"
    elif 'january' in question_lower or 'jan' in question_lower:
        return "result = df[df['date'].str.contains('2024-01')]['sales'].sum()"
    elif 'february' in question_lower or 'feb' in question_lower:
        return "result = df[df['date'].str.contains('2024-02')]['sales'].sum()"
    elif 'march' in question_lower or 'mar' in question_lower:
        return "result = df[df['date'].str.contains('2024-03')]['sales'].sum()"
    elif 'april' in question_lower or 'apr' in question_lower:
        return "result = df[df['date'].str.contains('2024-04')]['sales'].sum()"
    elif 'may' in question_lower:
        return "result = df[df['date'].str.contains('2024-05')]['sales'].sum()"
    elif 'q1' in question_lower or 'quarter 1' in question_lower:
        return "result = df[df['date'].str.contains('2024-0[1-3]')]['sales'].sum()"
    elif 'q2' in question_lower or 'quarter 2' in question_lower:
        return "result = df[df['date'].str.contains('2024-0[4-6]')]['sales'].sum()"
    elif 'customer' in question_lower and 'unique' in question_lower:
        return "result = df['customer_id'].nunique()"
    elif 'laptop' in question_lower and 'north' in question_lower:
        return "result = df[(df['product'] == 'Laptop') & (df['region'] == 'North')]['sales'].sum()"
    elif 'laptop' in question_lower:
        return "result = df[df['product'] == 'Laptop']['sales'].sum()"
    elif 'monitor' in question_lower:
        return "result = df[df['product'] == 'Monitor']['sales'].sum()"
    elif 'mouse' in question_lower:
        return "result = df[df['product'] == 'Mouse']['sales'].sum()"
    elif 'keyboard' in question_lower:
        return "result = df[df['product'] == 'Keyboard']['sales'].sum()"
    elif 'north' in question_lower:
        return "result = df[df['region'] == 'North']['sales'].sum()"
    elif 'south' in question_lower:
        return "result = df[df['region'] == 'South']['sales'].sum()"
    elif 'east' in question_lower:
        return "result = df[df['region'] == 'East']['sales'].sum()"
    elif 'west' in question_lower:
        return "result = df[df['region'] == 'West']['sales'].sum()"
    elif 'count' in question_lower or 'how many' in question_lower:
        return "result = len(df)"
    else:
        return "result = df.describe()"

def execute_code(code, df):
    try:
        code = code.replace("```python", "").replace("```", "").strip()
        local_vars = {"df": df, "pd": pd}
        exec(code, {"__builtins__": __builtins__, "pd": pd}, local_vars)
        return local_vars.get("result", "No result returned")
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    st.title("📊 AI-Powered Sales Data Dashboard")
    st.markdown("### Analyze sales data with natural language queries")
    
    df = load_data()
    
    tab1, tab2, tab3 = st.tabs(["📈 Overview", "🤖 AI Query", "📋 Raw Data"])
    
    with tab1:
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Sales", f"${df['sales'].sum():,.2f}")
        with col2:
            st.metric("Total Orders", f"{len(df):,}")
        with col3:
            st.metric("Avg Order Value", f"${df['sales'].mean():,.2f}")
        with col4:
            st.metric("Unique Customers", f"{df['customer_id'].nunique():,}")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Sales by Product")
            product_sales = df.groupby("product")["sales"].sum().sort_values(ascending=False)
            fig = px.bar(product_sales, x=product_sales.index, y=product_sales.values,
                        labels={"x": "Product", "y": "Sales ($)"})
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Sales by Region")
            region_sales = df.groupby("region")["sales"].sum()
            fig = px.pie(region_sales, values=region_sales.values, names=region_sales.index)
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader("Sales Over Time")
        df_copy = df.copy()
        df_copy['date'] = pd.to_datetime(df_copy['date'])
        daily_sales = df_copy.groupby("date")["sales"].sum().reset_index()
        fig = px.line(daily_sales, x="date", y="sales", labels={"date": "Date", "sales": "Sales ($)"})
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("🤖 Ask Questions About Your Data")
        st.markdown("Try: *Total sales in Q1* | *Laptop sales in North* | *Sales in March* | *Top 5 products*")
        
        question = st.text_input("Enter your question:", placeholder="What were the total sales?")
        
        if st.button("🔍 Analyze", type="primary"):
            if question:
                with st.spinner("AI is analyzing your question..."):
                    df_info = f"Columns: {list(df.columns)}\nShape: {df.shape}\nSample:\n{df.head(3).to_string()}"
                    
                    code = get_llm_response(question, df_info)
                    
                    st.markdown("**Generated Code:**")
                    st.code(code, language="python")
                    
                    result = execute_code(code, df)
                    
                    st.markdown("**Result:**")
                    if isinstance(result, pd.DataFrame):
                        st.dataframe(result, use_container_width=True)
                    elif isinstance(result, pd.Series):
                        st.dataframe(result.to_frame(), use_container_width=True)
                    else:
                        st.write(result)
            else:
                st.warning("Please enter a question")
    
    with tab3:
        st.subheader("Raw Dataset")
        
        col1, col2 = st.columns([3, 1])
        with col2:
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="💾 Download CSV",
                data=csv,
                file_name="sales_data.csv",
                mime="text/csv",
            )
        
        st.dataframe(df, use_container_width=True)
        
        st.markdown("**Dataset Statistics:**")
        st.write(df.describe())

if __name__ == "__main__":
    main()
