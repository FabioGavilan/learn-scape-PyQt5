import sys
from PyQt5.QtCore import pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QLabel, QMessageBox
from PyQt5.QtGui import QIcon
from PyQt5 import uic
import pickle
from OnFirstStartup import OnFirstStartup
from LevelHandler import LevelHandler

from StudyingWindow import StudyingWindow

class MainWindow(QMainWindow):
    def __init__(self, *args, **kwargs):
        super(MainWindow, self).__init__(*args, **kwargs)
        self.setWindowIcon(QIcon("sources/book.png"))
        uic.loadUi("sources/LearnScapeMainWindow.ui", self)
        self.easter_egg_counter = 0
        self.username = "Fabitastic"
        
        
        #opening all the data
        self.main_xp = pickle.load(open("sources/data/main_xp.dat", "rb"))
        self.main_level = pickle.load(open("sources/data/main_level.dat", "rb"))
        
        self.dedication_xp = pickle.load(open("sources/data/dedication_xp.dat", "rb"))
        self.dedication_level = pickle.load(open("sources/data/dedication_level.dat", "rb"))
        
        self.productivity_level = pickle.load(open("sources/data/productivity_level.dat", "rb"))
        self.productivity_xp = pickle.load(open("sources/data/productivity_xp.dat", "rb"))
        
        self.studying_level = pickle.load(open("sources/data/studying_level.dat", "rb"))
        self.studying_xp = pickle.load(open("sources/data/studying_xp.dat", "rb"))
        
        #writing the data to the buttons and labels        
        self.__levelsOnStartup(self.main_xp, self.main_level, self.main_label, self.main_level_label, main = True)
        self.__levelsOnStartup(self.studying_xp, self.studying_level, self.studying_button ,self.studying_level_label)
        self.__levelsOnStartup(self.dedication_xp, self.dedication_level, self.dedication_button, self.dedication_level_label)
        self.__levelsOnStartup(self.productivity_xp, self.productivity_level, self.productivity_button, self.productivity_level_label)
        
        #connecting the buttons
        self.studying_button.clicked.connect(self.__clickedStudying)
        self.dedication_button.clicked.connect(self.__clickedDedication)
        self.productivity_button.clicked.connect(self.__clickedProductivity)
        self.info_button.clicked.connect(self.__clickedInfo)
        self.author_button.clicked.connect(self.__clickedAuthor)


        #initiating all the other windows
        self.studyingWindow = StudyingWindow()

        #connecting the signals from the windows to slots
        self.studyingWindow.submit.connect(self.__updateStudyingLevels)
        self.studyingWindow.cancel.connect(self.__cancelled)
        
    def __clickedStudying(self):
        print("Studying clicked")
        self.studyingWindow.show()
        self.close()

    def __clickedDedication(self):
        print("Dedication clicked")

    def __clickedProductivity(self):
        print("Productivity clicked")

    def __clickedInfo(self):
        QMessageBox.information(self, "Info", "This is the info")

    def __clickedAuthor(self):
        #hier is blijkbaar nog iets mis #gefixed
        self.easter_egg_counter += 1
        if self.easter_egg_counter == 69:
            QMessageBox.information(self, "Easter egg",
                                    "You crazy son of a gun.\n"
                                    "You clicked me 69 times.\n"
                                    "And so you found the easter egg.\n"
                                    "Congratulations!")
            self.easter_egg_counter = 0
    
    def __levelsOnStartup(self, xp, level, button, label, main = False):
        levelHandler = LevelHandler(level, xp)
        
        label.setText(f"{levelHandler.returnXpCounter()}")
        if main:
            button.setText(f"{levelHandler.returnLevel()} {self.username}")
        else:
            button.setText(f"Lvl: {levelHandler.returnLevel()}")
        
        
    @pyqtSlot(int)
    def __updateStudyingLevels(self, content):

        # Ik ben keihard verward waarom dees ni wil werken? Zooo vreeeemmmddd?????
        # gefixed, probleme, bij het niet bestaan van files (domme ik XD) en ook @property decorator voor de getter zat wat mis, hoewel ik het toch wel graag had gebruikt.
        xp = pickle.load(open("sources/data/studying_xp.dat", "rb"))
        #print(isinstance(xp, int))
        level = pickle.load(open("sources/data/studying_level.dat", "rb"))
        
        xp += int(round(content*1.8, 0))

        levelHandler = LevelHandler(level, xp)
        levelHandler.levelUp()
        self.studying_level_label.setText(f"{levelHandler.returnXpCounter()}")

        if levelHandler.returnLevel() > level:
            self.studying_button.setText(f"Lvl: {levelHandler.returnLevel()}")           
            pickle.dump(levelHandler.returnLevel(), open("sources/data/studying_level.dat", "wb"))
            
        pickle.dump(levelHandler.returnXp(), open("sources/data/studying_xp.dat", "wb"))
        
        
        self.show()
    
    @pyqtSlot()
    def __cancelled(self):
        self.show()


def main():
    # ok deze werkt, maar je moet gewoon voor zorgen dat bij mainwindow de labels ook al worden ingesteld bnaar de juiste waarden.
    try:
        open("sources/data/main_level.dat")
    except FileNotFoundError:
        firstStartup = OnFirstStartup()

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

