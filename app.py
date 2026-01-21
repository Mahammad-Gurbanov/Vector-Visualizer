from vector import Vector
from plot import create_plot, draw_vector
import streamlit as st


BLUE = "#0000F5"
RED = "#EA3337"
GREEN = "#377E21"
COL_NUM = 4
COMPONENT_DESCRIPTION = """
Components at most can have 2 decimal places. If you enter a component, 
with more than two decimal places, it will be rounded to 2 decimal places.
"""
MIN_COMPONENT = -1_000.00
MAX_COMPONENT = 1_000.00
DEFAULT_NUM_VECTORS = 2


def create_vector(x, y, color):
    """
        Create a vector by formatting its x and y values and adding a color.
        If x component is passed as type float, but all decimal points are zero,
        it will be converted into int. However, if its type float, and has
        non-zero decimals, it will be rounded to the second decimal place.
    """
    if int(x) == x and int(y) == y:
        return Vector(int(x), int(y), color)
    elif int(x) == x:
        return Vector(int(x), round(y, 2), color)
    return Vector(round(x, 2), round(y, 2), color)


@st.dialog("Modify vector")
def modify_vector():
    """
        Select which vector to modify, get new component values, and modify the
        vector.
    """
    vectors = st.session_state["vectors"]
    st.session_state["result_vector"] = None

    st.write(COMPONENT_DESCRIPTION)
    vector_names = [f"v{i + 1}" for i in range(len(vectors))]
    vector_to_modify = st.selectbox(
        "Select the vector you would like to modify",
        options=vector_names)
    idx = vector_names.index(vector_to_modify)
    color = vectors[idx].color

    x_component = st.number_input(label="x component", format="%.2f", value=0.00,
                            min_value=MIN_COMPONENT, max_value=MAX_COMPONENT)
    y_component = st.number_input("y component", format="%.2f", value=0.00,
                            min_value=MIN_COMPONENT, max_value=MAX_COMPONENT)

    done_btn = st.button("Done")

    if done_btn:
        new_vector = create_vector(x_component, y_component, color)
        vectors[idx] = new_vector
        st.session_state["vectors"] = vectors
        st.rerun()


@st.dialog("Dot Product")
def display_dot_product(vector_1, vector_2, dot_product):
    message = f"Dot product of {vector_1} and {vector_2} is {dot_product}"
    st.write(message)


def compute_ax_limits():
    """
        Compute the ax limit, by multiplying the abs value of the largest
        component by 1.5
    """
    vectors_local = st.session_state["vectors"][:]
    result_vector = st.session_state["result_vector"]
    if result_vector is not None:
        vectors_local.append(result_vector)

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

if "result_vector" not in st.session_state:
    st.session_state["result_vector"] = None

if "vectors" not in st.session_state:
    st.session_state["vectors"] = [Vector(3,4, BLUE), Vector(4,3, RED)]
    fig, ax = create_plot()
else:
    x_lim = y_lim = compute_ax_limits()
    fig, ax = create_plot(x_lim, y_lim)

st.title("Vector visualizer", text_alignment="center")
st.write(short_explanation)
st.divider()


# Get all vectors
vectors = st.session_state["vectors"]
all_vectors = vectors[:]

vector_names = [f":blue[v1]", ":red[v2]"]
if st.session_state["result_vector"] is not None:
    vector_names.append(":green[result]")
    all_vectors.append(st.session_state["result_vector"])

for v in all_vectors:
    draw_vector(ax, v.x, v.y, v.color)
st.pyplot(fig)

st.subheader("Current Vectors", text_alignment="center")
vector_data = {
        "Vector names": vector_names,
        "Vector components": [str(v) for v in all_vectors],
        "Vector magnitudes": [f"{v.find_magnitude():.2f}" for v in all_vectors]
    }
st.table(vector_data)

col1, col2, col3, col4 = st.columns(COL_NUM, gap="medium")

with col1:
    modify_btn = st.button("Modify")

with col2:
    add_btn = st.button("Add", icon="➕")

with col3:
    subtract_btn = st.button("Subtract", icon="➖",
                             help="Subtract v2 from v1")

with col4:
    dot_product_btn = st.button("Dot Product")

if modify_btn:
    modify_vector()

if add_btn:
    vector1, vector2 = vectors[0], vectors[1]
    total = vector1 + vector2
    res = create_vector(total.x, total.y, GREEN)
    if (st.session_state["result_vector"] is None or
            st.session_state["result_vector"] != res):
        st.session_state["result_vector"] = res
        st.rerun()

if subtract_btn:
    vector1, vector2 = vectors[0], vectors[1]
    difference = vector1 - vector2
    res = create_vector(difference.x, difference.y,GREEN)
    if (st.session_state["result_vector"] is None or
            st.session_state["result_vector"] != res):
        st.session_state["result_vector"] = res
        st.rerun()

if dot_product_btn:
    vector1,vector2 = vectors[0], vectors[1]
    res = vector1.find_dot_product(vector2)
    display_dot_product(vector1, vector2, res)