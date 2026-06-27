import sqlite3
import sys
from PyQt6 import QtCore, QtWidgets
from PyQt6.QtWidgets import QMessageBox

from ui import Ui_MainWindow




def init_db():
    """Инициализация базы данных и создание таблицы, если её нет."""
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """
    )
    conn.commit()
    conn.close()


def add_book(title, author, year):
    """Добавление новой книги в базу данных."""
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year),
    )
    conn.commit()
    conn.close()


def fetch_all_books():
    """Получение всех записей из базы данных."""
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    conn.close()
    return rows


def search_books_by_title(title):
    """Поиск книг по названию (частичное совпадение)."""
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE title LIKE ?", (f"%{title}%",))
    rows = cursor.fetchall()
    conn.close()
    return rows


def update_book(book_id, title, author, year):
    """Обновление данных книги по её ID."""
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE books SET title = ?, author = ?, year = ? WHERE id = ?",
        (title, author, year, book_id),
    )
    conn.commit()
    conn.close()


def delete_book(book_id):
    """Удаление книги по её ID."""
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()





class BooksApp(QtWidgets.QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self) 
        self.setWindowTitle("Программа «Книги»")
        self.selected_book_id = None

        self.btn_add.clicked.connect(self.on_add)
        self.btn_show.clicked.connect(self.refresh_table)
        self.btn_search.clicked.connect(self.on_search)
        self.btn_update.clicked.connect(self.on_update)
        self.btn_delete.clicked.connect(self.on_delete)
        self.table_books.itemSelectionChanged.connect(self.on_select_row)

        self.refresh_table()

    def clear_inputs(self):
        """Очистка всех полей ввода на форме."""
        self.txt_title.clear()
        self.txt_author.clear()
        self.txt_year.clear()
        self.selected_book_id = None

    def refresh_table(self, rows=None):
        """Обновление данных в таблице на экране."""
        self.table_books.setRowCount(0)
        
        
        if rows is None or isinstance(rows, bool):
            rows = fetch_all_books()

        if not rows:
            return

        for row_number, row_data in enumerate(rows):
            self.table_books.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                if column_number == 0:
                    item.setFlags(
                        QtCore.Qt.ItemFlag.ItemIsSelectable
                        | QtCore.Qt.ItemFlag.ItemIsEnabled
                    )
                self.table_books.setItem(row_number, column_number, item)

    def on_add(self):
        """Обработчик нажатия на кнопку 'Добавить'."""
        t = self.txt_title.text().strip()
        a = self.txt_author.text().strip()
        y = self.txt_year.text().strip()

        if not t or not a or not y:
            QMessageBox.warning(
                self, "Ошибка", "Пожалуйста, заполните все поля!"
            )
            return
        try:
            add_book(t, a, int(y))
            self.refresh_table()
            self.clear_inputs()
        except ValueError:
            QMessageBox.critical(self, "Ошибка", "Год должен быть числом!")

    def on_search(self):
        """Обработчик нажатия на кнопку 'Найти'."""
        query = self.txt_title.text().strip()
        if not query:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите название в поле 'Название' для поиска!",
            )
            return
        results = search_books_by_title(query)
        self.refresh_table(results)

    def on_select_row(self):
        """Заполнение полей ввода данными из выбранной строки таблицы."""
        selected_ranges = self.table_books.selectedRanges()
        
        
        if not selected_ranges:
            return
            
        
        row = selected_ranges[0].topRow()

        
        if self.table_books.item(row, 0) is not None:
            self.selected_book_id = self.table_books.item(row, 0).text()
            self.txt_title.setText(self.table_books.item(row, 1).text())
            self.txt_author.setText(self.table_books.item(row, 2).text())
            self.txt_year.setText(self.table_books.item(row, 3).text())


    def on_update(self):
        """Обработчик нажатия на кнопку 'Изменить'."""
        if not self.selected_book_id:
            QMessageBox.warning(
                self, "Ошибка", "Выберите книгу из таблицы для изменения!"
            )
            return
        t = self.txt_title.text().strip()
        a = self.txt_author.text().strip()
        y = self.txt_year.text().strip()

        try:
            update_book(self.selected_book_id, t, a, int(y))
            self.refresh_table()
            self.clear_inputs()
        except ValueError:
            QMessageBox.critical(self, "Ошибка", "Год должен быть числом!")

    def on_delete(self):
        """Обработчик нажатия на кнопку 'Удалить'."""
        if not self.selected_book_id:
            QMessageBox.warning(
                self, "Ошибка", "Выберите книгу из таблицы для удаления!"
            )
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы уверены, что хотите удалить выбранную книгу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )

        if reply == QMessageBox.StandardButton.Yes:
            delete_book(self.selected_book_id)
            self.refresh_table()
            self.clear_inputs()



if __name__ == "__main__":
    init_db()
    app = QtWidgets.QApplication(sys.argv)
    window = BooksApp()
    window.show()
    sys.exit(app.exec())



# ОТВЕТЫ НА ВОПРОСЫ

# 1. CRUD — создание (Create), чтение (Read), обновление (Update), удаление (Delete).
# 2. Декомпозиция — разделение сложной задачи на мелкие простые части.
# 3. Текущая папка в Linux — команда pwd.
# 4. Localhost — локальный адрес самого компьютера (IP 127.0.0.1).


