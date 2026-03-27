import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt

class Calculator(QWidget):
    def __init__(self):
        super().__init__();
        self.result = QLabel("", self);
        self.one_button = QPushButton("1", self)
        self.two_button = QPushButton("2", self)
        self.three_button = QPushButton("3", self)
        self.four_button = QPushButton("4", self)
        self.five_button = QPushButton("5", self)
        self.six_button = QPushButton("6", self)
        self.seven_button = QPushButton("7", self)
        self.eight_button = QPushButton("8", self)
        self.nine_button = QPushButton("9", self)
        self.sum_button = QPushButton("+", self)
        self.subtract_button = QPushButton("-", self)
        self.multiply_button = QPushButton("X", self)
        self.divide_button = QPushButton(":", self)

        self.zero_button = QPushButton("0", self)
        self.clear_button = QPushButton("C", self)
        self.equal_button = QPushButton("=", self)

        self.one_button.clicked.connect(lambda: self.updateLabel("1"))
        self.two_button.clicked.connect(lambda: self.updateLabel("2"))
        self.three_button.clicked.connect(lambda: self.updateLabel("3"))
        self.four_button.clicked.connect(lambda: self.updateLabel("4"))
        self.five_button.clicked.connect(lambda: self.updateLabel("5"))
        self.six_button.clicked.connect(lambda: self.updateLabel("6"))
        self.seven_button.clicked.connect(lambda: self.updateLabel("7"))
        self.eight_button.clicked.connect(lambda: self.updateLabel("8"))
        self.nine_button.clicked.connect(lambda: self.updateLabel("9"))
        self.zero_button.clicked.connect(lambda: self.updateLabel("0"))

        self.sum_button.clicked.connect(lambda: self.updateLabel("+"))
        self.subtract_button.clicked.connect(lambda: self.updateLabel("-"))
        self.multiply_button.clicked.connect(lambda: self.updateLabel("*"))
        self.divide_button.clicked.connect(lambda: self.updateLabel("/"))

        self.clear_button.clicked.connect(lambda: self.updateLabel("C"))
        self.equal_button.clicked.connect(lambda: self.updateLabel("="))

        self.initUI()

    def updateLabel(self, text):
        try:
            if text == 'C':
                self.result.setText("")
            elif text == '=':
                equation = self.result.text()
                final_result = str(eval(equation))
                self.result.setText(final_result)
            else:
                original_text = self.result.text()
                transformed_text = original_text + text
                self.result.setText(transformed_text)
        except:
            self.result.setText("*ERROR*  - PRESS C")



    def initUI(self):
        self.setWindowTitle("Calculator")
        self.setFixedSize(700, 500)
        self.result.setAlignment(Qt.AlignCenter)

        vlayout1 = QVBoxLayout()
        vlayout2 = QVBoxLayout()
        vlayout3 = QVBoxLayout()
        vlayout4 = QVBoxLayout()

        vlayout1.addWidget(self.one_button)
        vlayout1.addWidget(self.four_button)
        vlayout1.addWidget(self.seven_button)
        vlayout1.addWidget(self.clear_button)

        vlayout2.addWidget(self.two_button)
        vlayout2.addWidget(self.five_button)
        vlayout2.addWidget(self.eight_button)
        vlayout2.addWidget(self.zero_button)

        vlayout3.addWidget(self.three_button)
        vlayout3.addWidget(self.six_button)
        vlayout3.addWidget(self.nine_button)
        vlayout3.addWidget(self.equal_button)

        vlayout4.addWidget(self.sum_button)
        vlayout4.addWidget(self.subtract_button)
        vlayout4.addWidget(self.multiply_button)
        vlayout4.addWidget(self.divide_button)

        hlayout = QHBoxLayout()
        hlayout.addLayout(vlayout1)
        hlayout.addLayout(vlayout2)
        hlayout.addLayout(vlayout3)
        hlayout.addLayout(vlayout4)

        self.result.setStyleSheet("font-size: 30px; font-weight: bold;")

        self.setStyleSheet("""
            QPushButton {
                color: black;
                font-size: 30px;
                font-weight: bold;
                min-width: 60px;
                min-height: 80px;
                background-color: #e1e1e1;
                border: 1px solid #adadad;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #d0d0d0;
            }

            QPushButton:pressed {
                background-color: #b0b0b0;
            }
        """)
        labelLayout = QVBoxLayout()
        labelLayout.addWidget(self.result)
        labelLayout.addLayout(hlayout)
        self.setLayout(labelLayout)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calculator = Calculator()
    calculator.show()
    sys.exit(app.exec_())