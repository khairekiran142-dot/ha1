import sys
sys.path.insert(1, '/home/pi/Desktop/AWHT/code/tester_files')
from PyQt4 import QtGui, QtCore

import numpy as np
import cv2
import global_var 
from global_files import*
import grplib 
from  Sql_db import *
import global_test_var as GV
from validation import Validate_fun
class Groupcreation(QtGui.QMainWindow, grplib.Ui_MainWindow):
    def __init__(self):
        super(Groupcreation, self).__init__()
        self.setupUi(self)
        
        '''  LineEdit to get connector name  '''
#        self.e1 = self.lineEdit_5
        
        '''  LineEdit to get total count of pins on connector  '''
#        self.e2 = self.lineEdit_2
        # self.spinBox.setEnabled(False)
        self.lineEdit_2.setEnabled(False)
        self.lineEdit_4.setEnabled(False)
        self.lineEdit_5.setEnabled(True)
        self.lineEdit_4.setText('continuity')
        self.r_data = []
        self.c_data = []
        self.nCavity = 0
        self.ConnList = []
        self.xls_connList = []
        # self.pushButton_2.clicked.connect(self.Save_Data)
        self.pushButton_import.clicked.connect(self.import_conData)
        # self.pushButton_clear.clicked.connect(self.clear_tbl)
        self.pushButton_save.clicked.connect(self.Save_Data)
        self.get_connNames()
        self.val = Validate_fun()
        self.ConnName = ""
    
 
     
##        self.pushButton_3.clicked.connect(self.close_main_window)
    def popupmeassage(self):
        msgBox = QMessageBox()
        msgBox.setIcon(QMessageBox.Information)
        msgBox.setText(self.quit_msg )
        msgBox.setWindowTitle("Message")
        msgBox.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)

        returnValue = msgBox.exec()
        if returnValue == QMessageBox.Ok:
            msgBox.close() 
        if returnValue == QMessageBox.Cancel:
            msgBox.close()   

    def close_main_window(self):
        global_var.state_machine = 23
        global_var.state_machine_flag = 1
        print('log', global_var.state_machine_flag, global_var.state_machine)

        '''  PushButton to call openf()  '''
    def setComboTxt(self,c,text):
        index = c.findText(text, QtCore.Qt.MatchFixedString)
        if index >= 0:
             c.setCurrentIndex(index)
    def add(self):
        
        allFieldsData = { 0: (self.lineEdit_6),
                              1: (self.lineEdit_3),
                              2: (self.lineEdit_4),
                              3: (self.lineEdit_5),
                              4: (self.tableWidget)}
        self.clear_highlights(allFieldsData, refresh=True)
        # get_lastCTpin()
        self.comboBox_8.clear()
        self.lineEdit_2.setEnabled(True)
        self.lineEdit_4.setEnabled(True)
        self.lineEdit_5.setEnabled(True)
        self.comboBox_8.clear()
        self.lineEdit_3.clear()
        self.lineEdit_3.setText(str(GV.row_select))
        self.lineEdit_4.clear()
        self.lineEdit_5.clear()
##        self.lineEdit_7.clear()
        self.lineEdit_6.clear()
        self.spinBox.setValue(0)
        self.spinBox_3.setValue(0)
        self.spinBox_2.setValue(0) 
        self.ConnList=[]
        for i in get_allConLib():
            self.ConnList.append(i[0])

        print(self.ConnList)
        for i in self.ConnList:
            self.comboBox_8.addItem(i)
        self.comboBox_8.currentIndexChanged.connect(self.selectConn)
        self.selectConn(0)
    def edit(self):
        # get_lastCTpin()
        try:
            allFieldsData = { 0: (self.lineEdit_6),
                              1: (self.lineEdit_3),
                              2: (self.lineEdit_4),
                              3: (self.lineEdit_5),
                              4: (self.tableWidget)}
            self.clear_highlights(allFieldsData, refresh=True)
            self.comboBox_8.clear()
##            print("GV.grp_id",GV.grp_id)
            self.lineEdit_3.setText(str(GV.row_select))
            self.read_gloabl1_db()
            self.ConnList=[]
            for i in range(len(GV.leakage_gbl)):
                if(GV.grp_id == GV.leakage_gbl[i][0] ):
                    print(GV.leakage_gbl[i][0])
                    self.spinBox.setValue(GV.leakage_gbl[i][1])

            for i in range(len(GV.switch_gbl)):
                if(GV.grp_id == GV.switch_gbl[i][0] ):
                    self.spinBox_3.setValue(GV.switch_gbl[i][1])

            for i in range(len(GV.led_gbl)):
                if(GV.grp_id == GV.led_gbl[i][0] ):
                    self.spinBox_2.setValue(GV.led_gbl[i][1])
            
                          
            for i in get_allConLib():
                self.ConnList.append(i[0])
            
            print(self.ConnList)
            for i in self.ConnList:
                self.comboBox_8.addItem(i)
            self.comboBox_8.currentIndexChanged.connect(self.selectConn)
            self.selectConn(0)
            self.setComboTxt(self.comboBox_7,self.data[6])
            self.setComboTxt(self.comboBox_2,self.data[7])
            self.setComboTxt(self.comboBox_4,self.data[8])
            self.setComboTxt(self.comboBox_5,self.data[9])
            self.setComboTxt(self.comboBox,self.data[10])
            self.setComboTxt(self.comboBox_6,self.data[11])
            
            self.comboBox_9.setCurrentIndex(int(self.data[1]))    
            self.lineEdit_6.setText(self.data[2])

            self.lineEdit_4.setText(self.data[4])
            self.lineEdit_5.setText(self.data[3])
            output=get_LibMap1(self.data[3])

            self.setComboTxt(self.comboBox_8,str(output[0][1]))
            self.WriteTable(self.tableWidget)
        except(IndexError):
            pass
            
    def ReadTable(self,table):
        try:
            number_of_rows = table.rowCount()
            data = []
            for i in range(number_of_rows):
                if (not(table.item(i,1)==None)):
                    if (len((table.item(i,1)).text())>0):
                        data.append(tuple([int(self.lineEdit_3.text()),int((table.item(i,0)).text()),int((table.item(i,1)).text()),int((table.item(i,2)).text())]))      
            self.val.validate_table(data, self.ConnName, self.nCavity)
            return (data)
        except:
            global_var.error_bit = 1
            global_var.error_msg = "Check for charactor in table"
    def WriteTable(self,table):
        data=[]
        self.tableWidget.setRowCount(0)
##        data=self.r_data[GV.grp_id-1]
        for i in range (len(self.r_data)):
            if(self.r_data[i][0]==GV.grp_id and self.r_data[i][4]=='CT'):
                data.append(self.r_data[i])
                
##        print("data....",data)
        for j in range (len(data)):
            self.tableWidget.insertRow(j)
            self.tableWidget.setItem(j, 0,QtGui.QTableWidgetItem(str(data[j][1])))
            self.tableWidget.setItem(j, 1,QtGui.QTableWidgetItem(str(data[j][2])))
            self.tableWidget.setItem(j, 2,QtGui.QTableWidgetItem(str(data[j][3])))

    def read_gloabl1_db(self):
        Grp_1=DownloadGlobal_Grp1()
        for i in Grp_1:
            if (i[0]==GV.grp_id):

                self.data=i
                self.r_data=DownloadGlobal_Grp2()
   
    def selectConn(self,i):

        try:
            binimg = get_conn_Image(self.comboBox_8.currentText())[0][0]
            nparr = np.fromstring(binimg, np.uint8)
            

            self.img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            self.img = cv2.cvtColor(self.img, cv2.COLOR_BGR2RGB)
            self.Cavities = get_conn_Cavity(self.comboBox_8.currentText())
    ##        print(self.Cavities)
            self.nCavity = len(self.Cavities)
            self.tableWidget.setRowCount(0)
    #        k=0
    #        k=self.tableWidget.rowCount()
    #        print(k)
            Cavity=[]
            xs = []
            ys = []
            fontscale=1/3
            clone = self.img.copy()
            for k in self.Cavities:
                clone = cv2.putText(clone, str(k[2]), (int(k[3])-4,int(k[4])-4), cv2.FONT_HERSHEY_SIMPLEX,  
                                    fontscale, (255, 0, 0), 1, cv2.LINE_AA)
                Cavity.append(k[2])
                xs.append(k[3])
                ys.append(k[4])
            #self.lineEdit_5.setText(self.comboBox_8.currentText())
            self.lineEdit_2.setText(str(self.nCavity))
            ''' convert cv2 image to qt image  '''
            cvt2qt = QtGui.QImage(clone.data, clone.shape[1], clone.shape[0], QtGui.QImage.Format_RGB888)
            ''' convert qt image to qt pixmap  '''
            pixmap = QtGui.QPixmap.fromImage(cvt2qt);
            ''' set pixmap on label  '''
            self.label.setPixmap(pixmap);
            for j in range(self.nCavity):
                self.tableWidget.insertRow(j)
                self.tableWidget.setItem(j, 0,QtGui.QTableWidgetItem(str(Cavity[j])))
        except:
            print("Connector not selected")
            


    def Save_Data(self):
        try:
            GV.r_data=[]
    #==================================globalfr2save==========================
    ##        print("GV.r_data...........",GV.r_data)
            
            print("GV.LstHWP........",GV.LstHWP,GV.lstCTP)
            FPos = self.lineEdit_6.text()
            GrpNo = int(self.lineEdit_3.text())
            FixTyp = self.lineEdit_4.text()
            self.ConnName = self.lineEdit_5.text()
            print("ConnName",GrpNo,self.ConnName,len(self.ConnName),FixTyp,FPos)
            leakcheck = self.comboBox_9.currentText()
            NaviStat = self.comboBox_7.currentText()
            ConnPres = self.comboBox_2.currentText()
            SecLock = self.comboBox_4.currentText()
            SensIn = self.comboBox_5.currentText()
            EjeStat = self.comboBox.currentText()
            FixAct = self.comboBox_6.currentText()
            
            
            self.nCavity = int(self.lineEdit_2.text())
            libname = str(self.comboBox_8.currentText())
            if(leakcheck=='Yes'):
                LeakStat=1
            else:
                LeakStat=0
                
            if(LeakStat==1):
                # GV.LstHWP=GV.LstHWP+1
                GV.Leakage=self.spinBox.value()
                x=(GrpNo,0,GV.Leakage,0,'LT')
                # print("GV.Leakage",GV.Leakage)
                GV.r_data.append(x)

            if(NaviStat=='Yes'):
                # GV.LstHWP=GV.LstHWP+1
                GV.navigation=self.spinBox_2.value()
                x=(GrpNo,0,GV.navigation,0,'NV')
                print("GV.navigation",GV.navigation)
                GV.r_data.append(x)

            if(ConnPres=='Yes'):
                # GV.LstHWP=GV.LstHWP+1
                GV.connpresence = self.spinBox_3.value()
                x=(GrpNo,0,GV.connpresence,0,'SW')
                print("GV.connpresence",GV.connpresence)
                GV.r_data.append(x)

            if(SecLock=='Yes'):
                # GV.LstHWP=GV.LstHWP+1
                GV.seclock = self.spinBox_4.value()
                x=(GrpNo,0,GV.seclock,0,'SL')
                GV.r_data.append(x)

            if(SensIn=='Yes'):
                # GV.LstHWP=GV.LstHWP+1
                GV.sensor_input=self.spinBox_5.value()
                x=(GrpNo,0,GV.sensor_input,0,'SI')
                GV.r_data.append(x)

            if(EjeStat=='Yes'):
                # GV.LstHWP=GV.LstHWP+1
                GV.ejectorstatus=self.spinBox_6.value()
                x=(GrpNo,0,GV.ejectorstatus,0,'ES')
                GV.r_data.append(x)

            if(FixAct=='Yes'):
                # GV.LstHWP=GV.LstHWP+1
                GV.fix_actuation = self.spinBox_7.value()
                print("fic actuation",GV.fix_actuation)
                x=(GrpNo,0,GV.fix_actuation,0,'FA')
                GV.r_data.append(x)

            
            tabledata = self.ReadTable(self.tableWidget)
            if global_var.error_bit == 1:
                msg = QtGui.QMessageBox.question(self, 'Error!', global_var.error_msg)
                global_var.error_bit = 0
                global_var.error_msg = ""
                return 0
            if type(tabledata) != list:
                emptyData = tabledata
            for i in range(len(tabledata)):
                GrpNo=tabledata[i][0]
                cavityno=tabledata[i][1]
                GV.LstHWP=tabledata[i][2]
                #GV.lstCTP=GV.lstCTP+1
                GV.lstCTP=tabledata[i][3]
                x=(GrpNo,cavityno,GV.LstHWP,GV.lstCTP,'CT')
                GV.r_data.append(x)
            
            #-- validation for fields before save --#
            allFieldsData = { 0: (FPos, self.lineEdit_6),
                              1: (GrpNo, self.lineEdit_3),
                              2: (FixTyp, self.lineEdit_4),
                              3: (self.ConnName, self.lineEdit_5),
                              4: (tabledata, self.tableWidget)}
            self.clear_highlights(allFieldsData)

            emptyData = 0
            for i in range(len(allFieldsData)):
                if allFieldsData[i][0] == ''and i != 4:
                    lineEdits = allFieldsData[i][1]
                    lineEdits.setStyleSheet("border: 2px solid red;")
                    emptyData = 1
                else:
                    if allFieldsData[i][0] == []:
                        tableWidget = allFieldsData[i][1]
                        tableWidget.setStyleSheet("""QTableWidget {
                                                    border-top: 2px solid red;    
                                                    border-bottom: 2px solid red; 
                                                    border-left: 2px solid red;   
                                                    border-right: 2px solid red;  
                                                }""")
                        emptyData = 1

            if emptyData > 0:
                if emptyData == 1:
                    emptyData = 0
                    self.quit_msg = "Mandatory fields not Filled"
                    self.popupmeassage()
                    return 0                    # if mandetory fields are empty then program will stop from here
                if emptyData == 2:
                    emptyData = 0
                    self.quit_msg = "Mandatory fields not Filled"
                    self.popupmeassage()
                    return 0 

            c_data = [tuple([GrpNo,LeakStat,FPos,self.ConnName,FixTyp,self.nCavity,NaviStat,
                            ConnPres,SecLock,SensIn,EjeStat,FixAct])]
            print("GV.r_data",GV.r_data)
            print("c_data",c_data)
            UploadGlobal_Grp2(GV.r_data)
            UploadGlobal_Grp1(c_data)
            UploadLocal_Grp1(c_data,GV.Location_No)
            UploadLibMap(tuple([GrpNo,self.ConnName,libname]))
            self.quit_msg = " Data Saved Succesfully "
            self.popupmeassage()
        except Exception as e :
            print(f"error : {e}")

    def clear_highlights(self, allFieldsData, refresh=False):

        if refresh==False:
            for i in range(len(allFieldsData)): 
                if allFieldsData[i][0] != '' and i != 4:    
                    lineEdits = allFieldsData[i][1] 
                    lineEdits.setStyleSheet("color: rgb(0, 170  , 255);")
                else:   
                    if allFieldsData[i][0] != []:   
                        tableWidget = allFieldsData[i][1]   
                        tableWidget.setStyleSheet("")   
        elif refresh==True:
            for i in range(len(allFieldsData)): 
                if i == 4:
                    tableWidget = allFieldsData[i]
                    tableWidget.setStyleSheet("")  
                else:
                    lineEdits = allFieldsData[i]
                    lineEdits.setStyleSheet("color: rgb(0, 170  , 255);")  

    def get_connNames(self):

        '''
        To read sheet names (which suppose to be connector names)\
        and dilplay all in Connector Library list

        '''
        try:
            # self.comboBox_8.removeItem("Excel File Missing")
            path= "/home/pi/Desktop/IO_table.xlsx"
            x1= pd.ExcelFile(path)
            for i in x1.sheet_names:
                self.xls_connList.append(i)
        except:
            # pass
            self.comboBox_8.addItem("Excel File Missing")
            print("PATH Error: Excel File")
        
        # no_cons= len(self.ConnList)
        for i in self.ConnList:
            self.comboBox_8.addItem(i)
        self.tableWidget.removeRow(0)
    
    def import_conData(self):
        
        self.clear_tbl()
        if global_var.clear_bit == 1:
            msg = QtGui.QMessageBox.question(self, 'Information', "First clear a table")
        else:
            selected_con= self.comboBox_8.currentText().strip()
            print(selected_con)
            # con_data(selected_con)
            try:
                Validate = Validate_fun()
                path = '/home/pi/Desktop/IO_table.xlsx'
                con_data = pd.read_excel(path,sheet_name=selected_con)
                x= con_data['group_no'].to_list()
                groupNO = int(x[0])
                print(groupNO)

                x1= con_data['Fixture position'].to_list()
                Fixture_position = str(x1[0])
                print(Fixture_position)

                x2=con_data["no of cavity"].to_list()
                no_cavities=int(x2[0])
                print(no_cavities)

                x6=con_data["Fixture type"].to_list()
                Module_type=x6[0]
                print(Module_type)

                x3=con_data["connector name"].to_list()
                name_con= x3[0].strip()
                print(name_con)

                x5=con_data["Pin Function"].to_list()
                x5_1=[str(x) for x in x5]
                Special_pins= [x for x in x5_1 if x != "nan" and x != "CNT"]
                print(Special_pins)

                x4=con_data["Continiouty No"].to_list()
                y=x4[len(Special_pins):]
                CT_pins=[x for x in y]
                print('CT_pins' ,CT_pins)
                Validate.validate(CT_pins, name_con, "Continuty point")

                x7=con_data["HW Pin"].to_list()
                x7_1 = [x for x in x7]
                HW_pins = [x for x in x7_1 if x != "nan"]
                Validate.validate(HW_pins, name_con, "Hardware point")
                print('HW_pins',HW_pins)
            except:
                if selected_con in self.xls_connList:    
                    print("Something wrong in IO Table(Excel File)")  
                    global_var.error_bit = 1
                    global_var.error_msg = "check for extra/empty values  in excel file"
                else:
                    global_var.error_bit = 1
                    global_var.error_msg = "connector data not present"
            if global_var.error_bit == 1:
                msg = QtGui.QMessageBox.question(self, 'Error!', global_var.error_msg)
                global_var.error_bit = 0
                global_var.error_msg = ""
                return 0
                
            # self.tableWidget.setItem(0, 0,QtGui.QTableWidgetItem(str(no_cavities)))

            if Module_type == "CNT":
                self.lineEdit_4.setText(str(Module_type))
            else:
                msg = QtGui.QMessageBox.question(self, 'Error!', "Module type not matched")
                return 0
            self.lineEdit_3.setText(str(GV.row_select))
            self.lineEdit_2.setText(str(no_cavities))
            self.lineEdit_6.setText(str(Fixture_position))

            for i in range(len(Special_pins)):     # loop is checking excel file for special pins and if available enable that funciton and set pin value 
               
                if Special_pins[i]=="VAC":
                    self.comboBox_9.setCurrentIndex(1)
                    self.spinBox.setValue(HW_pins[i])
                if  Special_pins[i]=="LED":
                    self.comboBox_7.setCurrentIndex(1)
                    self.spinBox_2.setValue(HW_pins[i])
                if  Special_pins[i]=="SW":
                    self.comboBox_2.setCurrentIndex(1)
                    self.spinBox_3.setValue(HW_pins[i])
                # if "VAC" in Special_pins:
                #     self.comboBox_9.setCurrentIndex(1)
                #     self.spinBox.setText(str(HW_pins[]))
                # if "LED" in Special_pins:
                #     self.comboBox_7.setCurrentIndex(1)
                # if "SW" in Special_pins:
                #     self.comboBox_2.setCurrentIndex(1)

            for j in range(no_cavities):
                self.tableWidget.insertRow(j)
                self.tableWidget.setItem(j, 0,QtGui.QTableWidgetItem(str(j+1)))
            ctPins = [int(x) for x in CT_pins]
            for j in range(len(ctPins)):
                self.tableWidget.setItem(j, 2,QtGui.QTableWidgetItem(str(ctPins[j])))

            temp_lst=[int(x) for x in HW_pins[len(Special_pins):]]
            for j in range(len(temp_lst)):
                self.tableWidget.setItem(j, 1,QtGui.QTableWidgetItem(str(temp_lst[j])))
            temp_lst.clear()
            global_var.clear_bit=1

    def clear_tbl(self):
        """ To clear all page Grp_lib
        """

        global_var.clear_bit=0
        print("clear pressed")
        row_count = self.tableWidget.rowCount()
        for i in reversed(range(row_count)):
            self.tableWidget.removeRow(i)
        self.comboBox_9.setCurrentIndex(0)
        self.spinBox.setValue(0)
        self.comboBox_7.setCurrentIndex(0)
        self.spinBox_2.setValue(0)
        self.comboBox_2.setCurrentIndex(0)
        self.spinBox_3.setValue(0)
        self.lineEdit_3.clear()
        self.lineEdit_2.clear()
        self.lineEdit_4.clear()
        self.lineEdit_6.clear()

    # def Save(self):
    #     GV.prevCon_lastPin = GV.HW_pins[-1]
    #     GV.prevCon_lastPin1 = GV.CT_pins[-1]
    #        sys.exit(app.exec_())

##if __name__ == "__main__":
##    app = QtGui.QApplication(sys.argv)
##    w = Groupcreation()
##    w.show()
##    sys.exit(app.exec_())