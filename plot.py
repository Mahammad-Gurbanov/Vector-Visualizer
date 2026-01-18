from matplotlib import pyplot as plt
import numpy as np


BLACK = "#000000"
DIST_FROM_ARROW_TO_AX_LIMITS = 1
X_LABEL_POS = (1.01, 0.53)
Y_LABEL_POS = (0.5, 1.01)
TITLE_PADDING = 25


def setup_axis(ax_local, x_max=10, y_max=10):
    """ Create a cartesian coordinate plane, with axes centered at origin. """
    ax_local.set(xlim=(-x_max - DIST_FROM_ARROW_TO_AX_LIMITS,
                        x_max + DIST_FROM_ARROW_TO_AX_LIMITS),
                 ylim=(-y_max - DIST_FROM_ARROW_TO_AX_LIMITS,
                  y_max + DIST_FROM_ARROW_TO_AX_LIMITS),
                 aspect="equal"
                 )
    ax_local.spines['bottom'].set_position('zero')
    ax_local.spines['left'].set_position('zero')
    ax_local.spines['top'].set_visible(False)
    ax_local.spines['right'].set_visible(False)


def setup_axis_labels(ax_local):
    """ Create labels for both axes."""
    ax_local.set_xlabel("x")
    ax_local.xaxis.set_label_coords(*X_LABEL_POS)

    ax_local.set_ylabel("y", rotation=0)
    ax_local.yaxis.set_label_coords(*Y_LABEL_POS)


if __name__=="__main__":
    plt.style.use("seaborn-v0_8-bright")
    fig, ax = plt.subplots()
    ax.set_title("Vector visualization",pad=TITLE_PADDING)

    setup_axis(ax)
    setup_axis_labels(ax)
    ax.grid(visible=True,which="both")

    plt.tight_layout()
    plt.show()