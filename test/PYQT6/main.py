import sys
from PyQt5.QtWidgets import QApplication, QDialog
from PyQt5 import QtWidgets
from clase_dolares import Ui_Dialog

class MiApp(QDialog):
    def __init__(self):
        super(MiApp, self).__init__()
        self.ui=Ui_Dialog() #acceder a widgets del diseñador
        self.ui.setupUi(self)
    
    def convertir_dol(self):
        pesos = float(self.ui.textmontopesos.toPlainText())
        cambio = float(self.ui.)

if __name__ == "__main__":
    app=QApplication(sys.argv)
    window=MiApp()
    window.show()
    sys.exit(app.exec_())