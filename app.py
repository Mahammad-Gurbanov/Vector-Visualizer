from vector import Vector
from plot import create_plot, draw_vector
import streamlit as st


BLUE = "#0000F5"
RED = "#EA3337"
COL_NUM = 4
COMPONENT_DESCRIPTION = """
Components at most can have 2 decimal places. If you enter a component, 
with more than two decimal places, it will be rounded to 2 decimal places.
"""
MIN_COMPONENT = -1_000.00
MAX_COMPONENT = 1_000.00


def create_vector(x, y):
    """
        Create a vector by formatting its x and y values. If x component is
        passed as type float, but all decimal points are zero, it will be
        converted into int. However, if its type float, and has non-zero
        decimals, it will be rounded to the second decimal place.
    """
    if int(x) == x and int(y) == y:
        return Vector(int(x), int(y))
    elif int(x) == x:
        return Vector(int(x), round(y, 2))
    return Vector(round(x, 2), round(y, 2))


@st.dialog("Modify vector")
def modify_vector():
    """
        Select which vector to modify, get new component values, and modify the
        vector.
    """
    st.write(COMPONENT_DESCRIPTION)
    vectors = st.session_state["vectors"]
    vector_names = [f"v{i + 1}" for i in range(len(vectors))]
    vector_to_modify = st.selectbox(
        "Select the vector you would like to modify",
        options=vector_names)
    idx = vector_names.index(vector_to_modify)

    x_component = st.number_input(label="x component", format="%.2f", value=0.00,
                            min_value=MIN_COMPONENT, max_value=MAX_COMPONENT)
    y_component = st.number_input("y component", format="%.2f", value=0.00,
                            min_value=MIN_COMPONENT, max_value=MAX_COMPONENT)

    done_btn = st.button("Done")

    if done_btn:
        new_vector = create_vector(x_component, y_component)
        vectors[idx] = new_vector
        st.session_state["vectors"] = vectors
        st.rerun()


def compute_ax_limits():
    """
        Compute the ax limit, by multiplying the abs value of the largest
        component by 1.5
    """
    vectors_local = st.session_state["vectors"]
    vector = vectors_local[0]
    max_component = max(abs(vector.x), abs(vector.y))
    for v in vectors_local:
        if max_component <= max(abs(v.x), abs(v.y)):
            max_component = max(abs(v.x), abs(v.y))
    return max_component * 1.5

short_explanation = """
This website allows you to visualize two-dimensional vectors and perform basic
operations such as addition, subtraction, and the dot product. The magnitude of
each vector is calculated automatically with an error of ±0.01.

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

if modify_btn:
    modify_vector()