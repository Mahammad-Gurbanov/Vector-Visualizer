# 2D Vector Visualizer
This is a personal project aimed at introducing students to 2D vectors not only
in an algebraic sense, but also in a visual way. The application performs simple
vector operations and displays their results by drawing them on a Cartesian
coordinate system.

---

## Features
- Visualize 2D vectors in a Cartesian coordinate system
- Modify vectors using a GUI
- Perform vector addition, subtraction, and dot product
- Automatically calculate vector magnitudes with ±0.01 error
- Color-coded vectors for clarity
- Dynamically scaled axes based on vector components


> **Note:** Currently, the app only supports two user-defined vectors to keep
> the visualization clear. Support for three or more vectors may be added in the 
> future.

---
## Installation  
Clone the repository and install the required packages:  

```bash  
git clone https://github.com/Mahammad-Gurbanov/Vector-Visualizer 
cd Vector-Visualizer  
pip install -r requirements.txt 
``` 

---
## Usage
```bash 
run streamlit app.py
```

### Default Graph
When the application starts, a Cartesian coordinate system is displayed with two
default vectors: <4, 3> shown in red and <3, 4> shown in blue.

![Default Graph](assets/default_graph.png)

### Info about Vectors and Buttons
The table displays the vector names (with appropriate colors), their components,
and their magnitudes rounded to the second decimal place. The available buttons
are **Modify**, **Add**, **Subtract**, and **Dot Product**.

> **Note:** Since the **Subtract** button on its own may be ambiguous, a tooltip
> labeled *"Subtract v2 from v1"* has been added for clarity.

![Info about Vectors and Buttons](assets/vector_info_and_buttons.png)

### Modify Button
Clicking the **Modify** button opens a popup window where the user can select
which vector to modify from a dropdown list and input new x and y components.

Each component can be specified with up to two decimal places. If more decimal
digits are entered, the value is automatically rounded. Component values must
lie between **−1000** and **1000**. If an invalid value is entered, a tooltip is
displayed and the input is reset to zero.

When the **Done** button is pressed, the modified vector replaces the original one.

![Modify Button](assets/modify.png)

### Add and Subtract Buttons
Clicking the **Add** button computes the sum of the two vectors and adds the
resulting vector (in green) as a new row in the table. The result is also
visualized on the Cartesian coordinate system as a green vector.

Due to space limitations, the table and the graph are shown in separate
screenshots below:

![Vector Addition – Graph](assets/addition_graph.png)
![Vector Addition – Table](assets/addition_table.png)

The graph is dynamically scaled to "fit" the resulting vector, preventing it
from overflowing while keeping the display size of the graph consistent.

The **Subtract** button behaves in the same way, except that the resulting
vector is computed as **v1 − v2** and displayed using the same visual conventions.

> **Note:** If the **Modify** button is pressed after using the **Add** or
> **Subtract** buttons, the result vector will be removed from both the table
> and the graph.

### Dot Product Button
Clicking the **Dot Product** button opens a popup window that displays the dot
product of **v₁** and **v₂**. The message is formatted as:

*"Dot product of (components of v₁) and (components of v₂) is (result)"*

![Dot Product Popup](assets/dot_product.png)

The popup simply shows the result and does not modify the table or graph.

## Live Demo

You can try the project online here: [2D Vector Visualizer](https://2d-vector-visualizer.streamlit.app)


**Created by:** *Mahammad Gurbanov*