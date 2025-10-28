import sys
import random
import math
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas


# Simple Monte Carlo π estimator with a small Tkinter UI and embedded plot.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QMessageBox
)
import matplotlib.pyplot as plt

def monte_carlo(samples: int = 20000, seed: int | None = None, points: int = 200):
    if seed is not None:
        random.seed(seed)
    inside = 0
    xs = []
    estimates = []
    step = max(1, samples // points)
    for i in range(1, samples + 1):
        x = random.random()
        y = random.random()
        if x * x + y * y <= 1.0:
            inside += 1
        if i % step == 0 or i == samples:
            xs.append(i)
            estimates.append(4.0 * inside / i)
    return xs, estimates

class PiEstimatorWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Monte Carlo π estimator (PyQt5)")
        self.canvas = None

        main_layout = QVBoxLayout()
        controls_layout = QHBoxLayout()

        controls_layout.addWidget(QLabel("Samples:"))
        self.samples_edit = QLineEdit("20000")
        self.samples_edit.setMaximumWidth(120)
        controls_layout.addWidget(self.samples_edit)

        controls_layout.addWidget(QLabel("Seed (optional):"))
        self.seed_edit = QLineEdit("")
        self.seed_edit.setMaximumWidth(120)
        controls_layout.addWidget(self.seed_edit)

        self.generate_btn = QPushButton("Generate")
        self.generate_btn.clicked.connect(self.on_generate)
        controls_layout.addWidget(self.generate_btn)

        main_layout.addLayout(controls_layout)
        self.setLayout(main_layout)

        # placeholder area for the plot
        self.plot_container = QVBoxLayout()
        main_layout.addLayout(self.plot_container)

        # initial plot
        self.on_generate()

    def on_generate(self):
        samples_text = self.samples_edit.text().strip()
        if not samples_text.isdigit() or int(samples_text) <= 0:
            QMessageBox.warning(self, "Invalid input", "Samples must be a positive integer.")
            return
        samples = int(samples_text)

        seed_text = self.seed_edit.text().strip()
        seed = None
        if seed_text != "":
            valid_seed = seed_text.lstrip("-").isdigit()
            if not valid_seed:
                QMessageBox.warning(self, "Invalid input", "Seed must be an integer or left empty.")
                return
            seed = int(seed_text)

        xs, estimates = monte_carlo(samples=samples, seed=seed)
        self.draw_plot(xs, estimates, samples)

    def draw_plot(self, xs, estimates, samples):
        fig = plt.Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(xs, estimates, label="MC estimate", marker="o", markersize=3)
        ax.axhline(math.pi, color="red", linestyle="--", label="π")
        ax.set_xlabel("Samples")
        ax.set_ylabel("Estimated π")
        ax.set_title(f"Monte Carlo π estimate (samples={samples})")
        ax.legend()
        ax.grid(True)

        if self.canvas is not None:
            # remove previous canvas widget
            self.plot_container.removeWidget(self.canvas)
            self.canvas.setParent(None)

        self.canvas = FigureCanvas(fig)
        self.plot_container.addWidget(self.canvas)
        self.canvas.draw()

if __name__ == "__main__" and len(sys.argv) == 1:
    app = QApplication(sys.argv)
    win = PiEstimatorWindow()
    win.show()
    sys.exit(app.exec_())
