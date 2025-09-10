import streamlit as st

def generate_arithmetic_sequence(first_term: float, difference: float, n_terms: int):
    """Generate n_terms of an arithmetic sequence."""
    return [first_term + i * difference for i in range(n_terms)]

def generate_geometric_sequence(first_term: float, ratio: float, n_terms: int):
    """Generate n_terms of a geometric sequence."""
    return [first_term * (ratio ** i) for i in range(n_terms)]

def sum_geometric_series(first_term: float, ratio: float, n_terms: int):
    """Calculate the sum of the first n terms of a geometric series."""
    if ratio == 1:
        return first_term * n_terms
    return first_term * (1 - ratio**n_terms) / (1 - ratio)

# Streamlit App
st.title("📐 Sequence Generator")

st.write("Generate Arithmetic or Geometric sequences and view their properties.")

# Choice between arithmetic or geometric
seq_type = st.radio("Choose sequence type:", ["Arithmetic", "Geometric"])

if seq_type == "Arithmetic":
    st.subheader("Arithmetic Sequence")
    first_term = st.number_input("Enter the first term (a₁):", value=1.0, step=1.0)
    difference = st.number_input("Enter the common difference (d):", value=1.0, step=1.0)
    n_terms = st.number_input("Enter the number of terms (n):", min_value=1, value=10, step=1)

    if st.button("Generate Arithmetic Sequence"):
        sequence = generate_arithmetic_sequence(first_term, difference, n_terms)
        st.subheader("Generated Sequence:")
        st.write(sequence)
        st.line_chart(sequence)

else:
    st.subheader("Geometric Sequence")
    first_term = st.number_input("Enter the first term (a₁):", value=1.0, step=1.0)
    ratio = st.number_input("Enter the common ratio (r):", value=2.0, step=1.0)
    n_terms = st.number_input("Enter the number of terms (n):", min_value=1, value=10, step=1)

    if st.button("Generate Geometric Sequence"):
        sequence = generate_geometric_sequence(first_term, ratio, n_terms)
        series_sum = sum_geometric_series(first_term, ratio, n_terms)

        st.subheader("Generated Sequence:")
        st.write(sequence)
        st.line_chart(sequence)

        st.subheader("Sum of Series:")
        st.write(series_sum)
