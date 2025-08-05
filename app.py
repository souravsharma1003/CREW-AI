import streamlit as st
from main import run_agents
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Product Comparison Bot", layout="wide")
st.title("Product Comparison Bot")
st.markdown("Enter product names, links, or upload PDFs to compare and find the best one.")

with st.form("compare_form"):
    col1, col2 = st.columns(2)

    with col1:
        product1_name_or_link = st.text_input("Product 1 (name or link)")
        product1_pdf = st.file_uploader("Or upload Product 1 PDF", type="pdf")

    with col2:
        product2_name_or_link = st.text_input("Product 2 (name or link)")
        product2_pdf = st.file_uploader("Or upload Product 2 PDF", type="pdf")

    submitted = st.form_submit_button("Compare Products")

if submitted:
    with st.spinner("Fetching and comparing products..."):
        try:
            if product1_pdf:
                with open("product1.pdf", "wb") as f:
                    f.write(product1_pdf.read())
                product1_source = "product1.pdf"
            else:
                product1_source = product1_name_or_link

            if product2_pdf:
                with open("product2.pdf", "wb") as f:
                    f.write(product2_pdf.read())
                product2_source = "product2.pdf"
            else:
                product2_source = product2_name_or_link

            output = run_agents(product1_source, product2_source)
            final_output = getattr(output, "final_output", str(output))
            st.session_state["comparison_result"] = final_output
            st.success("Comparison complete!")
        except Exception as e:
            st.error(f"Error: {e}")

if "comparison_result" in st.session_state:
    st.subheader("Comparison & Recommendation")
    st.markdown(st.session_state["comparison_result"])
    st.download_button(
        label="Download Report",
        data=st.session_state["comparison_result"],
        file_name="product_comparison.txt",
        mime="text/plain"
    )
