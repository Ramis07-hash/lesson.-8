from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(680, 500)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)

       
        self.lbl_title = QtWidgets.QLabel(parent=self.centralwidget)
        self.lbl_title.setGeometry(QtCore.QRect(20, 20, 80, 20))
        self.lbl_title.setText("Название:")

        self.txt_title = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.txt_title.setGeometry(QtCore.QRect(110, 20, 200, 25))

        self.lbl_author = QtWidgets.QLabel(parent=self.centralwidget)
        self.lbl_author.setGeometry(QtCore.QRect(20, 55, 80, 20))
        self.lbl_author.setText("Автор:")

        self.txt_author = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.txt_author.setGeometry(QtCore.QRect(110, 55, 200, 25))

        self.lbl_year = QtWidgets.QLabel(parent=self.centralwidget)
        self.lbl_year.setGeometry(QtCore.QRect(20, 90, 80, 20))
        self.lbl_year.setText("Год:")

        self.txt_year = QtWidgets.QLineEdit(parent=self.centralwidget)
        self.txt_year.setGeometry(QtCore.QRect(110, 90, 100, 25))

       
        self.btn_add = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btn_add.setGeometry(QtCore.QRect(340, 20, 100, 28))
        self.btn_add.setText("Добавить")

        self.btn_show = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btn_show.setGeometry(QtCore.QRect(450, 20, 100, 28))
        self.btn_show.setText("Показать")

        self.btn_search = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btn_search.setGeometry(QtCore.QRect(560, 20, 100, 28))
        self.btn_search.setText("Найти")

        self.btn_update = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btn_update.setGeometry(QtCore.QRect(340, 55, 100, 28))
        self.btn_update.setText("Изменить")

        self.btn_delete = QtWidgets.QPushButton(parent=self.centralwidget)
        self.btn_delete.setGeometry(QtCore.QRect(450, 55, 100, 28))
        self.btn_delete.setText("Удалить")

        
        self.table_books = QtWidgets.QTableWidget(parent=self.centralwidget)
        self.table_books.setGeometry(QtCore.QRect(20, 140, 640, 320))
        self.table_books.setColumnCount(4)
        self.table_books.setHorizontalHeaderLabels(
            ["ID", "Название", "Автор", "Год"]
        )
        self.table_books.setSelectionBehavior(
            QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows
        )
        self.table_books.setSelectionMode(
            QtWidgets.QAbstractItemView.SelectionMode.SingleSelection
        )
        self.table_books.horizontalHeader().setSectionResizeMode(
            1, QtWidgets.QHeaderView.ResizeMode.Stretch
        )

        MainWindow.setCentralWidget(self.centralwidget)
