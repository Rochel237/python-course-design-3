import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Create the figure and axes
fig, ax = plt.subplots()

# Create an empty red line
ln, = ax.plot([], [], '-', color='r', lw=1)

# Text template for the time display
time_template = 'LOVE = %.1fs'
time_text = ax.text(
    0.05,
    0.9,
    '',
    transform=ax.transAxes
)


def init():
    # Set the X-axis range
    ax.set_xlim(-3, 3)

    # Set the Y-axis range
    ax.set_ylim(-2, 3)

    return ln,


def update(ii):
    xdata = []
    ydata = []

    # Left half
    for i in range(0, 183):
        xi = (182 - i) / 100
        xdata.append(0.01 * i - 1.82)

        inner = 3.3 - xi ** 2

        # Avoid taking the square root of a negative number
        if inner < 0:
            root = 0.0
        else:
            root = np.sqrt(inner)

        yi = (
            xi ** (2 / 3)
            + 0.9 * root * np.cos(ii * np.pi * xi)
        )

        # Keep only the real part and round the value
        yi = float(np.real(yi))
        yi = np.around(yi, decimals=3)
        ydata.append(yi)

    # Right half
    for i in range(0, 182):
        xi = i / 100
        xdata.append(xi)

        inner = 3.3 - xi ** 2

        # Avoid taking the square root of a negative number
        if inner < 0:
            root = 0.0
        else:
            root = np.sqrt(inner)

        yi = (
            xi ** (2 / 3)
            + 0.9 * root * np.cos(ii * np.pi * xi)
        )

        # Keep only the real part and round the value
        yi = float(np.real(yi))
        yi = np.around(yi, decimals=3)
        ydata.append(yi)

    # Convert the data to real NumPy arrays
    xdata = np.asarray(xdata, dtype=float)
    ydata = np.asarray(ydata, dtype=float)

    # Update the line and time text
    ln.set_data(xdata, ydata)
    time_text.set_text(time_template % (ii))

    return ln,


# Create the animation
ani = FuncAnimation(
    fig,
    update,
    np.linspace(0, 13.14, 100),
    init_func=init,
    interval=100
)

# Save the animation as a GIF using Pillow
ani.save(
    'love.gif',
    writer='pillow',
    fps=60
)

# Display the animation window
plt.show()