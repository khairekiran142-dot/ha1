from PyQt4 import QtGui, QtCore
from  Sql_db import *
import global_test_var as GV
import global_var
import conn_lib_list
import re
import pandas as pd
from datetime import datetime
import copy, io, os, shutil
from PIL import Image
from pathlib import Path
from PopUp_module import PopMsg, SelectionTableDialog

class ConnlibraryList(QtGui.QMainWindow, conn_lib_list.Ui_MainWindow):
    connLibRAM: dict = {}
    def __init__(self):
        super(ConnlibraryList, self).__init__()
        self.setupUi(self)

        self.popUp = PopMsg()
        self.pushButton_2.setEnabled(False)

        self.pushButton.clicked.connect(self.add)
        self.pushButton_2.clicked.connect(self.DB_To_RAM)
        self.pushButton_3.clicked.connect(self.export_all)
        self.pushButton_4.clicked.connect(self.import_lib)
        self.tableWidget_2.setSelectionMode(QtGui.QAbstractItemView.ExtendedSelection)

    def add(self):
        global_var.state_machine = 24
        global_var.state_machine_flag = 1

    def DB_To_RAM(self):
        cursor = sql_connection()
        self.connLibRAM = get_all_conn_data(cursor)
        
    def ram_to_ui(self):
        try:
            self.tableWidget_2.setRowCount(0)
            if len(self.connLibRAM) is not 0:
                keys = list(self.connLibRAM.keys())
                for i in range(len(self.connLibRAM)):
                    row = self.tableWidget_2.rowCount()
                    self.tableWidget_2.insertRow(row)
                    self.tableWidget_2.setItem(row, 0, QtGui.QTableWidgetItem(str(row+1)))
                    self.tableWidget_2.setItem(row, 1, QtGui.QTableWidgetItem(str(keys[i])))
        except Exception as e:
            print(f"Error in ram_to_ui : {e}")

    def export_all(self):
        """
        Export the connector library data to a CSV file and save the corresponding connector images to a specified directory.
        """
        try:
            tempRAM = copy.deepcopy(self.connLibRAM)
            current_datetime = datetime.now().strftime("%Y%m%d_%H%M%S")
            export_dir = f"{global_var.desktopPath}/Connector Library/connector_export_{current_datetime}"
            os.makedirs(f"{export_dir}/connector_images", exist_ok=True)
            progressBarMaxValue = len(self.connLibRAM)+1
            progress_dialog, progress_bar = self.popUp.show_processing(progressBarMaxValue)
            progress = 0
            onlyConnData = []
            for i, item in tempRAM.items():
                imageData = item.pop('connector_image')
                image = Image.open(io.BytesIO(imageData))
                image.save(f"{export_dir}/connector_images/{i}.jpeg")
                    
                if not onlyConnData:
                    onlyConnData = item['connector_info']
                else:
                    onlyConnData.extend(item['connector_info'])
                progress += 1
                progress_bar.setValue(progress)
        
            df = pd.DataFrame(onlyConnData, columns=['Connector Name', 'Cavity', 'X', 'Y', 'Shape', 'Size'])
            csv_filename = f"conn_data.csv"
            df.to_csv(f"{export_dir}/{csv_filename}", index=False)
            msg = f"Connector Library exported successfully. \nFile: connector_export_{current_datetime}"
            progress += 1
            progress_bar.setValue(progress)
            self.popUp.stop_processing(progress_dialog)
            self.popUp.show_info_message("Connector Library", msg)
        except Exception as e:
            shutil.rmtree(f"{export_dir}")
            self.popUp.stop_processing(progress_dialog)
            self.popUp.show_warrning_message('Connector Library', "Error: Something went wrong")
            print(f"Error in export_all : {e}")
        
    def update_ui(self):
        self.DB_To_RAM()
        self.ram_to_ui()

    def import_lib(self):
        try:
            folderPath = QtGui.QFileDialog.getExistingDirectory(self, 'Open file', '/home/pi/Desktop')
            print(f"File Path : {folderPath}")
            if folderPath:
                #read connector names and imapges
                lib1 = self.read_images_in_folder(f"{folderPath}/connector_images")
            

                existingConn = list(self.connLibRAM.keys())
                importedConn = [[i,conn[0]] for i,conn in enumerate(lib1, start=1)]

                selectionDialog = SelectionTableDialog(importedConn, ["Sr No","Connector Name"])
                selectionDialog.exec_()
                
                updatedLib1 = [conn for conn in lib1 if conn[0] in selectionDialog.selectedConns]
                isConnValid = self.conn_validation(existingConn, importedConn=updatedLib1)

                if not isConnValid[0]:
                    self.popUp.show_info_message("Import Connector Library", f"Duplicate connector found")
                    return 0
                
                df = pd.read_csv(f"{folderPath}/conn_data.csv")
                lib2 = df.values.tolist() 
                updatedLib2 = [conn for conn in lib2 if conn[0] in selectionDialog.selectedConns]    
                errorCode = upload_connector_data(updatedLib1, updatedLib2)
                if errorCode == -1:
                    self.popUp.show_warrning_message("Import Connector Library", "Import Failed \nDatabase Error")
                    return 0        
                self.popUp.show_info_message("Import Connector Library", "Import successful ")
                self.update_ui()
        except Exception as e:
            print(f"Error in import_lib: {e}")
            self.popUp.show_warrning_message("Import Connector Library", "Import Failed \nPlease contact KlapTech")

    def conn_validation(self, localConn: list, importedConn: list) -> tuple:
        for conn in importedConn:
            if conn[0] in localConn:
                return False, conn
        return True, None

    def read_images_in_folder(self, folder_path: str) -> list:
        """
        Reads image files from a specified folder and returns a list of tuples containing the file name and the binary data of each image.

        Args:
            folder_path (str): The path to the folder containing the image files.

        Returns:
            list: A list of tuples, where each tuple contains the file name and the binary data of an image file.
        """
        image_data_list = []

        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)

            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                try:
                    with open(file_path, 'rb') as image_file:
                        image_data = image_file.read()
                        image_data_list.append((filename[0:-5], image_data))
                except FileNotFoundError as e:
                    print(f"File not found error reading {file_path}: {e}")
                except PermissionError as e:
                    print(f"Permission error reading {file_path}: {e}")
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")

        return image_data_list