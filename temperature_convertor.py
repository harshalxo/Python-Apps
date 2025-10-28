import sys
from PyQt5.QtCore import Qt

#!/usr/bin/env python3
# temperature_convertor.py
# Simple temperature converter using PyQt5

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QComboBox, QVBoxLayout, QHBoxLayout, QMessageBox
)


class TempConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Temperature Converter")
        self.init_ui()

    def init_ui(self):
        # Input row
        self.input_edit = QLineEdit()
        self.input_edit.setPlaceholderText("Enter numeric temperature")
        self.unit_box = QComboBox()
        self.unit_box.addItems(["Celsius", "Fahrenheit", "Kelvin"])
        input_layout = QHBoxLayout()
        input_layout.addWidget(QLabel("Value:"))
        input_layout.addWidget(self.input_edit)
        input_layout.addWidget(QLabel("Unit:"))
        input_layout.addWidget(self.unit_box)

        # Buttons
        self.convert_btn = QPushButton("Convert")
        self.exit_btn = QPushButton("Exit")
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(self.convert_btn)
        btn_layout.addWidget(self.exit_btn)

        # Output labels
        self.c_label = QLabel("Celsius: —")
        self.f_label = QLabel("Fahrenheit: —")
        self.k_label = QLabel("Kelvin: —")

        out_layout = QVBoxLayout()
        out_layout.addWidget(self.c_label)
        out_layout.addWidget(self.f_label)
        out_layout.addWidget(self.k_label)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addLayout(btn_layout)
        main_layout.addLayout(out_layout)
        self.setLayout(main_layout)

        # Connections
        self.convert_btn.clicked.connect(self.convert)
        self.exit_btn.clicked.connect(self.close)
        self.input_edit.returnPressed.connect(self.convert)

    def convert(self):
        text = self.input_edit.text().strip()
        if text == "":
            self._show_error("Please enter a temperature value.")
            return
        try:
            value = float(text)
        except ValueError:
            self._show_error("Invalid number format.")
            return

        unit = self.unit_box.currentText()
        if unit == "Celsius":
            c = value
            f = c * 9.0 / 5.0 + 32.0
            k = c + 273.15
        elif unit == "Fahrenheit":
            f = value
            c = (f - 32.0) * 5.0 / 9.0
            k = c + 273.15
        else:  # Kelvin
            k = value
            if k < 0:
                self._show_error("Kelvin cannot be negative.")
                return
            c = k - 273.15
            f = c * 9.0 / 5.0 + 32.0

        # Format results
        self.c_label.setText(f"Celsius: {c:.2f} °C")
        self.f_label.setText(f"Fahrenheit: {f:.2f} °F")
        self.k_label.setText(f"Kelvin: {k:.2f} K")

    def _show_error(self, message):
        QMessageBox.warning(self, "Input error", message, QMessageBox.Ok)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = TempConverter()
    win.setFixedSize(400, 200)
    win.show()
    sys.exit(app.exec_())