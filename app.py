from vector import Vector
from plot import create_plot, draw_vector
import streamlit as st


BLUE = "#0000F5"
RED = "#EA3337"
COL_NUM = 4


def compute_ax_limits():
    """
        Compute the ax limit, by multiplying the abs value of the largest
        component by 1.5
    """
    vectors_local = st.session_state["vectors"]
    vector = vectors[0]
    max_component = max(abs(vector.x), abs(vector.y))
    for v in vectors_local:
        if max_component <= max(abs(v.x), abs(v.y)):
            max_component = max(abs(v.x), abs(v.y))
    return max_component * 1.5

short_explanation = """
This website allows you to visualize two-dimensional vectors and perform basic
operations such as addition, subtraction, and the dot product. The magnitude of
each vector is calculated automatically with an error of ±0.001.

Note: At the moment, only two vectors are supported to keep the visualization
clear. Support for multiple vectors and three-dimensional vectors may be added
in future versions.
"""

if "vectors" not in st.session_state:
    st.session_state["vectors"] = [Vector(3,4),Vector(4,3)]
    fig, ax = create_plot()
else:
    x_lim = y_lim = compute_ax_limits()
    fig, ax = create_plot(x_lim, y_lim)

vectors = st.session_state["vectors"]
vector_data = {
    "Vector names": [":blue[v1]", ":red[v2]"],
    "Vector components": [v for v in vectors],
    "Vector magnitudes": [f"{v.find_magnitude():.2f}" for v in vectors]
}

st.title("Vector visualizer", text_alignment="center")
st.write(short_explanation)
st.divider()
v1, v2 = vectors[0], vectors[1]
draw_vector(ax, v1.x, v1.y, color=BLUE)
draw_vector(ax, v2.x, v2.y, color=RED)
st.pyplot(fig)

st.subheader("Current Vectors", text_alignment="center")
st.table(vector_data)

col1, col2, col3, col4 = st.columns(COL_NUM, gap="medium")

with col1:
    modify_btn = st.button("Modify")

with col2:
    st.button("Add", icon="➕")

with col3:
    st.button("Subtract", icon="➖")

with col4:
    st.button("Dot Product")

