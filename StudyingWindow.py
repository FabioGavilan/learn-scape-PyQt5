from PyQt5.QtCore import pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QWidget, QMessageBox
from PyQt5.QtGui import QIcon
from PyQt5 import uic
import pickle


class StudyingWindow(QWidget):
    submit = pyqtSignal(int)
    cancel = pyqtSignal()
    
    def __init__(self, *args, **kwargs):
        super(StudyingWindow, self).__init__(*args, **kwargs)
        self.setWindowIcon(QIcon("sources/book.png"))
        uic.loadUi("sources/Studying.ui", self)

        self.time_line_edit.returnPressed.connect(self.__clickedSubmit)
        self.submit_button.clicked.connect(self.__clickedSubmit)
        self.cancel_button.clicked.connect(self.__clickedCancel)
      
    def __clickedSubmit(self):
        try:
            #print(type(int(self.time_line_edit.text())))
            #print(int(self.time_line_edit.text()))
            # Ok het klopt dat het een int geeft, maar om de een of andere reden geeft de submit dah een fout? 8Iets fout met de pickle.dump method? 
            self.submit.emit(int(self.time_line_edit.text()))   # Ik moet dus zien te vinden dat ik de text naar een int kan verplaatsen.
                                                                # Dees was het probleem dus niet.
            # print(int(self.time_line_edit.text()))
            self.time_line_edit.clear()
            self.close()
        except ValueError:
            QMessageBox.warning(self, "Wrong input", "Please only use numbers")
        
    def __clickedCancel(self):
        self.cancel.emit()
        self.close()
