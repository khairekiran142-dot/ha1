from PyQt4.QtGui import *
import sys
from PyQt4.QtCore import Qt

class PopMsg:

    def show_info_message(self, title: str, message: str, width: int=600) -> None:
        msg_box = QMessageBox()
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setIcon(QMessageBox.Information)
        msg_box.setFixedWidth(width)
        msg_box.exec_()

    def show_warrning_message(self, title: str, message: str, width: int=600) -> None:
        msg_box = QMessageBox()
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.setIcon(QMessageBox.Critical)
        msg_box.setFixedWidth(width)
        msg_box.exec_()

    def show_processing(self, max_value: int, msg: str = 'Process in progress \nPlease wait') -> object:
        """
        Creates a progress dialog with a progress bar to show the progress of a task.

        Args:
            max_value: The maximum value for the progress bar.

        Returns:
            A tuple containing the progress dialog and progress bar objects.
        """
        progress_dialog = QMessageBox()
        progress_dialog.setWindowTitle("Processing...")
        progress_dialog.setStandardButtons(QMessageBox.NoButton)
        progress_dialog.setFixedWidth(300)

        # Create a widget to hold the message and progress bar vertically
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setAlignment(Qt.AlignCenter)

        # Add message label
        message_label = QLabel(msg)
        layout.addWidget(message_label)

        # Add progress bar
        progress_bar = QProgressBar()
        progress_bar.setRange(0, max_value)
        layout.addWidget(progress_bar)

        # Set the widget as the layout for the QMessageBox
        progress_dialog.layout().addWidget(widget)

        # Adjust the size of the QMessageBox
        progress_dialog.setMinimumWidth(300)


        progress_dialog.show()

        return progress_dialog, progress_bar

    def stop_processing(self, progress_dialog):
        progress_dialog.accept()


class SelectionTableDialog(QDialog):
    selectedConns = None
    def __init__(self, data, headers):
        super(SelectionTableDialog, self).__init__()
        self.height = 1000
        self.width = 700
        self.setWindowTitle("Import Conectors")
        screen_resolution = QDesktopWidget().screenGeometry()
        windowX = screen_resolution.width()
        windowY = screen_resolution.height()
        x = windowX/2 - self.height/2
        y = windowY/2 - self.width/2

        self.setGeometry(x, y, self.height, self.width)

        self.tableWidget = QTableWidget(self)
        self.tableWidget.setRowCount(len(data))
        self.tableWidget.setColumnCount(len(data[0]))
        self.tableWidget.setHorizontalHeaderLabels(headers)
        self.tableWidget.horizontalHeader().setStretchLastSection(True)  # Set horizontal header properties
        self.tableWidget.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)

        for i, row in enumerate(data):
            for j, item in enumerate(row):
                self.tableWidget.setItem(i, j, QTableWidgetItem(str(item)))

        # Button at the bottom
        self.button = QPushButton("Start Import", self)
        self.button.clicked.connect(self.onButtonClick)

        self.selectAll = QPushButton("Select All", self)
        self.selectAll.clicked.connect(self.onSelectAll)

        # Layout
        layout = QVBoxLayout(self)
        layout.addWidget(self.tableWidget)
        layout.addWidget(self.selectAll)
        layout.addWidget(self.button)

    def onButtonClick(self):
        tableData = self.tableWidget.selectedItems()
        self.selectedConns = [conn.text() for idx,conn in enumerate(tableData, start=0) if self.convert_to_int(conn.text()) == False]
        self.accept()

    def onSelectAll(self):
        for row in range(self.tableWidget.rowCount()):
            for column in range(self.tableWidget.columnCount()):
                item = self.tableWidget.item(row, column)
                item.setSelected(True)

    @staticmethod
    def convert_to_int(input: str) -> bool:
        try:
            int(input)
            return True
        except:
            return False