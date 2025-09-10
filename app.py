import streamlit as st

def generate_arithmetic_sequence(first_term: float, difference: float, n_terms: int):
    """Generate n_terms of an arithmetic sequence."""
    return [first_term + i * difference for i in range(n_terms)]

# Streamlit App
st.title("📐 Arithmetic Sequence Generator")

st.write("This app generates an arithmetic sequence based on your inputs.")

# User inputs
first_term = st.number_input("Enter the first term (a₁):", value=1.0, step=1.0)
difference = st.number_input("Enter the common difference (d):", value=1.0, step=1.0)
n_terms = st.number_input("Enter the number of terms (n):", min_value=1, value=10, step=1)

if st.button("Generate Sequence"):
    sequence = generate_arithmetic_sequence(first_term, difference, n_terms)
    st.subheader("Generated Sequence:")
    st.write(sequence)
    st.line_chart(sequence)
