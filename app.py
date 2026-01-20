from vector import Vector
from plot import create_plot, draw_vector
import streamlit as st


BLUE = "#0000F5"
RED = "#EA3337"
COL_NUM = 4
short_explanation = """
This website allows you to visualize two-dimensional vectors and perform basic
operations such as addition, subtraction, and the dot product. The magnitude of
each vector is calculated automatically with an error of ±0.001.

Note: At the moment, only two vectors are supported to keep the visualization
clear. Support for multiple vectors and three-dimensional vectors may be added
in future versions.
"""
v1 = Vector(3, 4)
v2 = Vector(4, 3)
vector_data = {
    "Vector names": [":blue[v1]", ":red[v2]"],
    "Vector components": [v1, v2],
    "Vector magnitudes": [f"{v1.find_magnitude():.2f}",
                          f"{v2.find_magnitude(): .2f}"]
}
fig, ax = create_plot()

st.title("Vector visualizer", text_alignment="center")
st.write(short_explanation)
st.divider()
draw_vector(ax, v1.x, v1.y, color=BLUE)
draw_vector(ax, v2.x, v2.y, color=RED)
st.pyplot(fig)

st.subheader("Current Vectors", text_alignment="center")
st.table(vector_data)

col1, col2, col3, col4 = st.columns(COL_NUM, gap="medium")

with col1:
    st.button("Modify")

with col2:
    st.button("Add", icon="➕")

with col3:
    st.button("Subtract", icon="➖")

with col4:
    st.button("Dot Product")

