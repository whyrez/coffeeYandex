import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem
from PyQt6 import uic

app = QApplication(sys.argv)
window = QMainWindow()
uic.loadUi('main.ui', window)

def load_coffee():
    conn = sqlite3.connect('coffee.sqlite')
    cur = conn.cursor()
    cur.execute("SELECT * FROM coffee")
    rows = cur.fetchall()
    conn.close()

    window.tableWidget.setRowCount(len(rows))
    window.tableWidget.setColumnCount(7)

    headers = ["ID", "Название", "Обжарка", "Тип", "Вкус", "Цена", "Объем"]
    window.tableWidget.setHorizontalHeaderLabels(headers)

    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            text = str(value) if value is not None else ""
            if j == 3:
                text = "Молотый" if value == 1 else "В зернах"
            window.tableWidget.setItem(i, j, QTableWidgetItem(text))

window.btn_update.clicked.connect(load_coffee)
load_coffee()
window.resize(800, 500) # крч хз у меня монитор 2к надеюсь все норм

window.setWindowTitle("Кофеочек")
window.show()
sys.exit(app.exec())
