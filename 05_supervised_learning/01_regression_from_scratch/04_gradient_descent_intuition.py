"""Step 5.1.4: Gradient Descent Intuition — Effect of the Learning Rate (alpha).

Minimizes the simple 1D convex loss function:
    L(w) = (w - 3)^2
    dL/dw = 2 * (w - 3)

Compares three learning rates starting from w = 0.0 (true minimum is w = 3.0):
- alpha = 0.05 -> slow, steady convergence
- alpha = 0.40 -> fast convergence
- alpha = 2.10 -> overshooting and divergence
"""


def gradient_descent(alpha: float, epochs: int = 10) -> None:
    """Run 1D gradient descent on L(w) = (w - 3)^2 for a given learning rate."""
    w = 0.0
    print(f"\nLearning rate alpha = {alpha}")
    print("-" * 42)

    for epoch in range(epochs):
        loss = (w - 3) ** 2
        gradient = 2 * (w - 3)
        print(f"Epoch {epoch + 1:2d}: w = {w:10.4f}, loss = {loss:12.4f}")
        w = w - alpha * gradient


if __name__ == "__main__":
    # Small steps: converges slowly
    gradient_descent(alpha=0.05)

    # Well-tuned step size: converges rapidly toward w = 3.0
    gradient_descent(alpha=0.4)

    # Step size too large (> 1.0 for this parabola): overshoots and diverges
    gradient_descent(alpha=2.1)
