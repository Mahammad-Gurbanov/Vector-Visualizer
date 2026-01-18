from matplotlib import pyplot as plt
import numpy as np


BLACK = "#000000"
DIST_FROM_ARROW_TO_AX_LIMITS = 1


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



if __name__=="__main__":
    plt.style.use("seaborn-v0_8-bright")
    fig, ax = plt.subplots()
    ax.set_title("Vector visualization",pad=15)

    setup_axis(ax)
    ax.grid(visible=True,which="both")
    plt.tight_layout()
    plt.show()