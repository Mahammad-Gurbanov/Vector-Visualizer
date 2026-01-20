from matplotlib import pyplot as plt


BLACK = "#000000"
X_LABEL_POS = (1.03, 0.54)
Y_LABEL_POS = (0.49, 1.03)
X_ARROW_POS = (1.01, 0.5)
Y_ARROW_POS = (0.5, 1.01)
TITLE_PADDING = 25
ORIGIN = (0, 0)


def setup_axis(ax_local, x_max=10, y_max=10):
    """ Create a cartesian coordinate plane, with axes centered at origin. """
    ax_local.set(xlim=(-x_max, x_max),
                 ylim=(-y_max, y_max),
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


def draw_axis_arrowheads(ax_local):
    """ Draw arrowheads to the positive ends of x and y axes. """
    ax_local.plot(*X_ARROW_POS, transform=ax_local.transAxes, clip_on=False,
                  color="black", marker=">")
    ax_local.plot(*Y_ARROW_POS, transform=ax_local.transAxes, clip_on=False,
                  color="black", marker="^")


def delete_zeros_in_origin(ax_local):
    """
        Delete major ticks at the origin from both axes. Note that with a small
        tolerance all ticks will be deleted near the origin, when zoomed in.
    """
    tol = 1e-10
    x_ticks = ax_local.get_xticks()
    y_ticks = ax_local.get_yticks()

    x_ticks_without_zero = [tick for tick in x_ticks if abs(tick) > tol]
    y_ticks_without_zero = [tick for tick in y_ticks if abs(tick) > tol]

    ax_local.set_xticks(x_ticks_without_zero)
    ax_local.set_yticks(y_ticks_without_zero)


def draw_vector(ax_local, x, y, color):
    """
        Draw a vector with its tail at origin and its head at the point x, y.
        Select vectors color by using hex values, rgba colors as float values
        in the interval of [0, 1] 0->0, 1->255 or as simple color names.
    """
    ax_local.quiver(x, y, color=color, angles="xy", scale_units="xy", scale=1)


def create_plot(x_lim=10, y_lim=10):
    """
        Create a plot by combining other helper functions. Returns the figure and
        the axis that was plotted.
    """
    plt.style.use("seaborn-v0_8-bright")
    fig, ax = plt.subplots()
    ax.set_title("Vector visualization", pad=TITLE_PADDING)

    setup_axis(ax, x_lim, y_lim)
    setup_axis_labels(ax)
    draw_axis_arrowheads(ax)
    delete_zeros_in_origin(ax)
    ax.grid(visible=True, which="both")
    fig.tight_layout()
    return fig, ax



if __name__=="__main__":
    my_fig, my_ax = create_plot(0.5, 0.5)
    plt.show()