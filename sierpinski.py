import matplotlib.pyplot as plt
import math

def draw_triangle(ax, vertices):
    """Draw the outline of a triangle from a list of 3 (x, y) tuples."""
    v = vertices + [vertices[0]]
    xs = [p[0] for p in v]
    ys = [p[1] for p in v]
    ax.plot(xs, ys, color="black", linewidth=0.8)

def sierpinski(ax, vertices, depth):
    """Recursively draw the Sierpiński triangle up to the given depth."""
    draw_triangle(ax, vertices)
    if depth == 0:
        return

    # Compute midpoints of the triangle's sides
    A, B, C = vertices
    AB = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    BC = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    CA = ((C[0] + A[0]) / 2, (C[1] + A[1]) / 2)

    # Recursively draw the 3 corner triangles
    sierpinski(ax, [A, AB, CA], depth - 1)
    sierpinski(ax, [AB, B, BC], depth - 1)
    sierpinski(ax, [CA, BC, C], depth - 1)

def main():
    # Ask the user for the recursion depth
    try:
        depth = int(input("Enter the number of iterations (e.g., 4 or 5): "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    # Define an equilateral triangle
    side = 1.0
    h = math.sqrt(3) / 2 * side
    vertices = [
        (-side / 2, -h / 3),
        (side / 2, -h / 3),
        (0, 2 * h / 3)
    ]

    # Create the plot
    fig, ax = plt.subplots(figsize=(6, 6))
    sierpinski(ax, vertices, depth)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f"Sierpinski Triangle (Iterations = {depth})")

    plt.show()

if __name__ == "__main__":
    main()
