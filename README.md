# python‑course‑design‑3

**Author: Rochel Feukam**

## Python Course Design Project
This project uses `numpy` and `matplotlib` to generate an animated beating heart and export the result as a GIF file.

## 1. Project Introduction
This program draws a dynamic beating heart curve based on mathematical formulas. It uses `FuncAnimation` from Matplotlib to produce frame‑by‑frame animation. When executed, it will pop up a plotting window and save the animation locally as `love.gif`.

## 2. Main Features
- Generate heart‑shaped curve using mathematical parametric equations
- Create smooth beating heart animation
- Handle negative values to prevent square‑root errors
- Truncate numerical precision for stable plotting
- Display real‑time `LOVE` counter text on canvas
- Export animation to local GIF file with Pillow writer
- Adjustable axis bounds, frame rate and animation speed

## 3. Functions & Core Modules Used
- `numpy as np`: numerical calculation, array processing
- `matplotlib.pyplot as plt`: create figure and axes for plotting
- `matplotlib.animation.FuncAnimation`: build frame‑based animation
- `init()`: initialize plot axis limits before animation starts
- `update(ii)`: callback function for each animation frame, computes heart coordinates and refreshes line & text
- `ani.save()`: export animation into `love.gif`
- `plt.show()`: pop‑up graphical preview window

## 4. Technologies & Dependencies
- Python 3
- `numpy`
- `matplotlib`
- Pillow (required for GIF export)

> Install dependencies if missing:
> ```bash
> pip install numpy matplotlib pillow
> ```

## 5. File
- `heart_animation.py`

## 6. How to Run
1. Make sure required libraries are installed.
2. Open terminal in project directory.
3. Execute script:
```bash
python heart_animation.py
