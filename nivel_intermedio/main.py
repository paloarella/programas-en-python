import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6 import QtWidgets
from principal import Ui_MainWindow

class MiApp(QMainWindow):
    def __init__(self): #configuramos
        super(MiApp,self).__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.sumar)
    
    def sumar(self):
        try:
            num1=float(self.ui.textValor1.toPlainText()) #guarda el valor de la primer caja de texto
            num2=float(self.ui.textValor2.toPlainText())
            resultado=num1+num2
            self.ui.textResult.setText(f"Resultado: {resultado}")
        except ValueError:
            QtWidgets.QMessageBox.critical(self, "Error", "Por favor introduce un número válido")

if __name__ == "__main__":
    app=QApplication(sys.argv)
    window=MiApp()
    window.show()
    sys.exit(app.exec())
