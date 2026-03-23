
import global_var
from global_files import*
import component_test
import global_test_var as GV
from tester_files.Component_test import ComponentTest

class Component_Testing(QtGui.QMainWindow,component_test.Ui_MainWindow):   # class of contactus page

    def __init__(self):
        super(Component_Testing,self).__init__()
        self.setupUi(self)
        
##        self.pushButton_3.clicked.connect(self.close_window)
        self.tableWidget_2.clicked.connect(self.viewClicked)
        self.comboBox.currentIndexChanged.connect(self.changeUnit)
        # self.lineEdit_3.setValidator(QIntValidator(1, 999999))
        self.lineEdit_6.setValidator(QIntValidator(1, 20))
        self.lineEdit_4.setValidator(QIntValidator(1, 9999))
        self.lineEdit_5.setValidator(QIntValidator(1, 9999))
        self.pushButton_2.clicked.connect(self.learn)
        self.pushButton_5.clicked.connect(self.add)
        self.pushButton.clicked.connect(self.loadtodb)
        self.pushButton_3.clicked.connect(self.remove)
        self.pushButton_4.clicked.connect(self.clear_all)

    def changeUnit(self):
        if(self.comboBox.currentIndex()==0):
            self.comboBox_2.setCurrentIndex(0)
        elif(self.comboBox.currentIndex()==1):
            self.comboBox_2.setCurrentIndex(1)
        elif(self.comboBox.currentIndex()==2):
            self.comboBox_2.setCurrentIndex(2)
            
            
    def clickMethod(self):
        QtGui.QMessageBox.about(self, "Message", self.mess)

    def viewClicked(self):
        try:
            self.tableWidget_2.setSelectionBehavior(QTableWidget.SelectRows)
            row = self.tableWidget_2.currentRow()
            GV.Component_Type=(self.tableWidget_2.item(row,0)).text()
            GV.point1=(self.tableWidget_2.item(row,1)).text()
            GV.point2=(self.tableWidget_2.item(row,2)).text()
            GV.Comp_value=(self.tableWidget_2.item(row,3)).text()
            GV.Unit=(self.tableWidget_2.item(row,4)).text()
            GV.Tollerance=(self.tableWidget_2.item(row,5)).text()
            GV.Range=(self.tableWidget_2.item(row,6)).text()
            GV.LearnedValue=(self.tableWidget_2.item(row,7)).text()
            index = self.comboBox.findText(GV.Component_Type, QtCore.Qt.MatchFixedString)
            if index >= 0:
                 self.comboBox.setCurrentIndex(index)
            index1 = self.comboBox_2.findText(GV.Unit, QtCore.Qt.MatchFixedString)
            if index1 >= 0:
                 self.comboBox_2.setCurrentIndex(index1)
            self.lineEdit_3.setText(str(GV.Comp_value))
            self.lineEdit_6.setText(str(GV.Tollerance))
            self.lineEdit_4.setText(str(GV.point1))
            self.lineEdit_5.setText(str(GV.point2))
            self.lineEdit_7.setText(str(GV.Range))
            self.lineEdit_8.setText(str(GV.LearnedValue))

        except(AttributeError):
            print("Blank Row Selected")
        
    def close_window(self):
        global_var.state_machine = 1
        global_var.state_machine_flag = 1
        print('log', global_var.state_machine_flag, global_var.state_machine)

    def add(self):
        try:
            self.tableWidget_2.setSelectionBehavior(QTableWidget.SelectRows)
            row1 = self.tableWidget_2.currentRow()
            print(row1,type(row1),"jdbfILDJVB")
            if(row1>=0):
                GV.Component_Type=self.comboBox.currentText()
                GV.point1=self.lineEdit_4.text()
                GV.point2=self.lineEdit_5.text()
                GV.Comp_value=self.lineEdit_3.text()
                GV.Unit=self.comboBox_2.currentText()
                GV.Tollerance=self.lineEdit_6.text()
                GV.Range = self.lineEdit_7.text()
                GV.LearnedValue = self.lineEdit_8.text()
                if(len(GV.Comp_value)>0 and len(GV.Tollerance)>0 and len(GV.point1)>0 and len(GV.point2)>0 and len(GV.Range)>0 and len(GV.LearnedValue)>0):
                    self.tableWidget_2.setItem(row1, 0,QtGui.QTableWidgetItem(str(GV.Component_Type)))
                    self.tableWidget_2.setItem(row1, 1,QtGui.QTableWidgetItem(str(GV.point1)))
                    self.tableWidget_2.setItem(row1, 2,QtGui.QTableWidgetItem(str(GV.point2)))
                    self.tableWidget_2.setItem(row1, 3,QtGui.QTableWidgetItem(str(GV.Comp_value)))
                    self.tableWidget_2.setItem(row1, 4,QtGui.QTableWidgetItem(str(GV.Unit)))
                    self.tableWidget_2.setItem(row1, 5,QtGui.QTableWidgetItem(str(GV.Tollerance)))
                    self.tableWidget_2.setItem(row1, 6,QtGui.QTableWidgetItem(str(GV.Range)))
                    self.tableWidget_2.setItem(row1, 7,QtGui.QTableWidgetItem(str(GV.LearnedValue)))
                    # pt1=GV.virtual_pins[GV.Actual_pins.index(int(GV.point1))]
                    # pt2=GV.virtual_pins[GV.Actual_pins.index(int(GV.point2))]
                    # print("pt1,pt2",pt1,pt2)
                    self.lineEdit_3.clear()
                    self.lineEdit_6.clear()
                    self.lineEdit_4.clear()
                    self.lineEdit_5.clear()
                    self.lineEdit_7.clear()
                    self.lineEdit_8.setText(str(0))
                else:
                    self.mess="Fill All Values"
                    self.clickMethod()
            else:
                self.mess="Select Row First"
                self.clickMethod()
        except(ValueError):
            self.mess="Select Row You want to Edit\n  Or Enter Values"
            self.clickMethod()

    def loadtodb(self):
        try:
            componentTypes = []
            point1 = []
            point2 = []
            componentValues = []
            units = []
            tolerances = []
            ranges = []
            learnedValues = []
            
            for row in range(self.tableWidget_2.rowCount() - 1):
                # Extract data from each column in the row
                data = [
                    self.tableWidget_2.item(row, 0),
                    self.tableWidget_2.item(row, 1),
                    self.tableWidget_2.item(row, 2),
                    self.tableWidget_2.item(row, 3),
                    self.tableWidget_2.item(row, 4),
                    self.tableWidget_2.item(row, 5),
                    self.tableWidget_2.item(row, 6),
                    self.tableWidget_2.item(row, 7),
                ]
                
                # Check if any cell in the row is None or empty
                if any(item is None or item.text().strip() == '' for item in data):
                    # Optionally, handle or report incomplete rows
                    continue  # Skip rows with missing data
                
                # Append valid data to the lists
                componentTypes.append(data[0].text())
                point1.append(data[1].text())
                point2.append(data[2].text())
                componentValues.append(data[3].text())
                units.append(data[4].text())
                tolerances.append(data[5].text())
                ranges.append(data[6].text())
                learnedValues.append(data[7].text())

            if(len(componentTypes)>0 and len(point1)>0 and len(point2)>0 and len(componentValues)>0 and len(units)>0 and len(tolerances)>0 and len(ranges)>0 and len(learnedValues)>0):
                delete_component_testing(GV.Location_No)
                Uploadcomponent_data(GV.Location_No, componentTypes, point1, point2, componentValues, units, tolerances, ranges, learnedValues)
                self.mess="Saved Successfully"
                self.clickMethod()
            else:
                self.mess="Data Not Save!!!"
                self.clickMethod()
        except Exception as error:
            print(f"Error In loadtodb : {error}")

    def readvaluefrom_db(self):
        GV.data_Available=8
        self.tableWidget_2.clearContents()
        componentData = DownloadComp_data(GV.Location_No)
        if componentData:
            for row, rowData in enumerate(componentData):
                self.tableWidget_2.setItem(row, 0,QtGui.QTableWidgetItem(str(rowData[0])))
                self.tableWidget_2.setItem(row, 1,QtGui.QTableWidgetItem(str(rowData[1])))
                self.tableWidget_2.setItem(row, 2,QtGui.QTableWidgetItem(str(rowData[2])))
                self.tableWidget_2.setItem(row, 3,QtGui.QTableWidgetItem(str(rowData[3])))
                self.tableWidget_2.setItem(row, 4,QtGui.QTableWidgetItem(str(rowData[4])))
                self.tableWidget_2.setItem(row, 5,QtGui.QTableWidgetItem(str(rowData[5])))
                self.tableWidget_2.setItem(row, 6,QtGui.QTableWidgetItem(str(rowData[6])))
                self.tableWidget_2.setItem(row, 7,QtGui.QTableWidgetItem(str(rowData[7])))
    
    def learn(self):
        GV.point1=self.lineEdit_4.text()
        GV.point2=self.lineEdit_5.text()
        GV.Comp_value=self.lineEdit_3.text()
        GV.Tollerance=self.lineEdit_6.text()
        GV.Range = self.lineEdit_7.text()
        GV.LearnedValue = self.lineEdit_8.text()

        if(GV.point1 == '0'):
            self.mess="0 Is Not Valid! Check Point1"
            self.clickMethod()
        elif GV.point2 == '0':
            self.mess="0 Is Not Valid! Check Point2"
            self.clickMethod()
        elif(GV.Comp_value == '' or GV.Tollerance == '' or GV.point1 == '' or GV.point2 == '' or GV.Range == '' or GV.LearnedValue == ''):
            self.mess="Fill All Values"
            self.clickMethod()

        comptest = ComponentTest()
        GV.Component_Type=self.comboBox.currentText()
        if GV.Component_Type == 'Resistor':
            componentType =  1
            val = comptest.Resistance_value_learn(int(GV.point1),int(GV.point2))
            self.lineEdit_8.setText(str(val))
            print(f"val :{val}")
        elif GV.Component_Type == 'Capacitor':
            componentType = 2
            val,flag = comptest.capacitance_value_learn(int(GV.point1),int(GV.point2))
            if flag == True:
                self.lineEdit_8.setText(str(val))
            else:
                val=0
                self.lineEdit_8.setText(str(val))
                self.mess="No valid Capacitor found"
                self.clickMethod()
                #self.lineEdit_8.setText("No valid Capacitor found")

            print(f"val :{val}")
        elif GV.Component_Type == 'Diode':
            componentType = 3
            val = 0
            self.lineEdit_8.setText(str(val))
            print(f"val :{val}")

    def remove(self):
        try:
            selectedRows = self.tableWidget_2.selectedItems()
            if selectedRows:
                selectedRow = selectedRows[0].row()
                self.tableWidget_2.removeRow(selectedRow)
            else:
                self.mess="Select Row First"
                self.clickMethod()

        except Exception as error:
            print(f"Error In remove : {error}")

    def clear_all(self):
        try:
            self.tableWidget_2.clearContents()
        except Exception as error:
            print(f"Error In remove_all : {error}")    

##        
##def main():
##    app = QtGui.QApplication(sys.argv)
##    GUI = Component_Testing()  
##    GUI.show()
##    app.exec_()
##
##if __name__ == '__main__':
##    main()
