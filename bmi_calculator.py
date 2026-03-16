import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class BMICalculator(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("BMI Calculator")
        self.setFixedSize(400, 320)

        self.initUI()
        self.create_menu()

    def initUI(self):

        main_layout = QVBoxLayout()

        # Units
        unit_layout = QHBoxLayout()

        unit_label = QLabel("Units")
        self.unit_combo = QComboBox()
        self.unit_combo.addItems(["Metric"])

        unit_layout.addWidget(unit_label)
        unit_layout.addWidget(self.unit_combo)

        # Weight
        weight_layout = QHBoxLayout()

        weight_label = QLabel("Weight")
        self.weight_input = QLineEdit()
        kg_label = QLabel("kg")

        weight_layout.addWidget(weight_label)
        weight_layout.addWidget(self.weight_input)
        weight_layout.addWidget(kg_label)

        # Height
        height_layout = QHBoxLayout()

        height_label = QLabel("Height")
        self.height_input = QLineEdit()
        cm_label = QLabel("cm")

        height_layout.addWidget(height_label)
        height_layout.addWidget(self.height_input)
        height_layout.addWidget(cm_label)

        # Button
        calc_button = QPushButton("Calculate BMI")
        calc_button.clicked.connect(self.calculate_bmi)

        # BMI Result
        bmi_layout = QHBoxLayout()

        bmi_text = QLabel("Your BMI:")
        self.bmi_result = QLabel("0")

        self.bmi_result.setAlignment(Qt.AlignCenter)
        self.bmi_result.setStyleSheet("""
        background-color: #2ca02c;
        color: white;
        font-size: 26px;
        padding: 10px;
        """)

        bmi_layout.addWidget(bmi_text)
        bmi_layout.addWidget(self.bmi_result)

        # BMI Status
        self.status_label = QLabel("Status: ")
        self.status_label.setAlignment(Qt.AlignCenter)

        # Status bars
        status_layout = QHBoxLayout()

        under = QLabel("Underweight\n<18.5")
        normal = QLabel("Normal weight\n18.5 - 25")
        over = QLabel("Overweight\n25 - 30")
        obese = QLabel("Obese\n>30")

        under.setStyleSheet("background-color:#f5a623;color:white;padding:10px")
        normal.setStyleSheet("background-color:#4CAF50;color:white;padding:10px")
        over.setStyleSheet("background-color:#ff7043;color:white;padding:10px")
        obese.setStyleSheet("background-color:#d32f2f;color:white;padding:10px")

        under.setAlignment(Qt.AlignCenter)
        normal.setAlignment(Qt.AlignCenter)
        over.setAlignment(Qt.AlignCenter)
        obese.setAlignment(Qt.AlignCenter)

        status_layout.addWidget(under)
        status_layout.addWidget(normal)
        status_layout.addWidget(over)
        status_layout.addWidget(obese)

        # Add layouts
        main_layout.addLayout(unit_layout)
        main_layout.addLayout(weight_layout)
        main_layout.addLayout(height_layout)
        main_layout.addWidget(calc_button)
        main_layout.addLayout(bmi_layout)
        main_layout.addWidget(self.status_label)
        main_layout.addLayout(status_layout)

        self.setLayout(main_layout)

    # BMI calculation
    def calculate_bmi(self):

        try:

            weight = float(self.weight_input.text())
            height = float(self.height_input.text()) / 100

            bmi = weight / (height ** 2)

            self.bmi_result.setText(str(round(bmi, 1)))

            status = self.get_bmi_status(bmi)
            self.status_label.setText("Status: " + status)

        except:
            QMessageBox.warning(self, "Error", "Enter valid numbers")

    # BMI status
    def get_bmi_status(self, bmi):

        if bmi < 18.5:
            return "Underweight"

        elif bmi < 25:
            return "Normal weight"

        elif bmi < 30:
            return "Overweight"

        else:
            return "Obese"

    # Menu bar
    def create_menu(self):

        menubar = QMenuBar(self)

        file_menu = menubar.addMenu("File")
        help_menu = menubar.addMenu("Help")

        clear_action = QAction("Clear", self)
        clear_action.triggered.connect(self.clear_fields)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        help_action = QAction("How to use", self)
        help_action.triggered.connect(self.show_help)

        file_menu.addAction(clear_action)
        file_menu.addAction(exit_action)

        help_menu.addAction(help_action)

    # Clear fields
    def clear_fields(self):

        self.weight_input.clear()
        self.height_input.clear()
        self.bmi_result.setText("0")
        self.status_label.setText("Status: ")

    # Help window
    def show_help(self):

        QMessageBox.information(
            self,
            "Help",
            "Enter weight in kilograms and height in centimeters.\n"
            "Press 'Calculate BMI' to see the result."
        )


app = QApplication(sys.argv)

window = BMICalculator()
window.show()

sys.exit(app.exec_())