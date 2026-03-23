from CAN_Bus import *
import time
from collections import Counter

class ComponentTest:

    def __init__(self):
        print("Component testing start...")

    def voltage_test(self,pin_no):
        val=analog_read(pin_no)
        voltage=(val*0.000805)
        print("voltage",voltage)

        return voltage

    def capacitance_value_learn(self,net1,net2):
        timeout_seconds =5
        elaspsed_time = 0

        #Discharge previous charge
        single_write(net1, 0)
        time.sleep(1)

        #charge capacitor
        single_write(net1, 1)
        result = []

        start_time =time.time()
        flag = False
        init_val = analog_read(net2)
        result.append(init_val)
        target_value = init_val * 0.08 #95%

        while True:

            val = analog_read(net2)
            result.append(val)
            if val  <= target_value:
                flag = True
                break

            elaspsed_time =time.time() - start_time
            if elaspsed_time > timeout_seconds:
                flag = False
                break

        #check duplicate to insure charging discharging nature
        if flag == True:
            duplicate_flag = self.check_charging_nature(result,init_val)
            if duplicate_flag == False:
                print("Duplicates values found charging nature absent")
                flag = False

        elaspsed_time_us=round(elaspsed_time*1000)  
        print(f" result:{result}")

        # clear charge capacitor
        single_write(net1, 0)
        return elaspsed_time_us,flag


    def check_charging_nature(self,values,init_val):
        """
        checking charging curve value should be linearly fall, so we
        can conlude capacitor present.
        """
        flag = False
        if values[0] > 8:
            average_val= sum(values)/len(values)
            lower_bound = 0.3*init_val
            higher_bound = 0.7*init_val
            
            if lower_bound <= average_val <=higher_bound :
                flag = True
                print("charging nature found")

        return flag
    
    def capacitance_value_test(self,net1,net2,value,tolerance):
        tolerance=tolerance/100
        timeout_seconds =5
        elaspsed_time = 0

        #Discharge previous charge
        single_write(net1, 0)
        time.sleep(1)

        #charge capacitor
        single_write(net1, 1)
        result = []

        start_time =time.time()
        flag = False
        init_val = analog_read(net2)
        result.append(init_val)
        target_value = init_val * 0.08 #95%

        while True:

            val = analog_read(net2)
            result.append(val)
            if val  <= target_value:
                flag = True
                break

            elaspsed_time =time.time() - start_time
            if elaspsed_time > timeout_seconds:
                flag = False
                break
        print(f"result:{result}")

        #check duplicate to insure charging discharging nature
        if flag == True:
            duplicate_flag = self.check_charging_nature(result,init_val)
            if duplicate_flag == False:
                print("Duplicates values found charging nature absent")
                flag = False

        elaspsed_time_us=round(elaspsed_time*1000)  
        print(f" elaspsed_time_us:{elaspsed_time_us}")

        # clear charge capacitor
        single_write(net1, 0)

        
        if flag == True:
            lower_bound = value - (tolerance*value)
            higher_bound = value + (tolerance*value)
            if lower_bound <= elaspsed_time_us <=higher_bound :
                flag = True
                print(f"valid Capacitance found:{value} ")
            else:
                flag = False


        return flag
    
    def Resistance_value_learn(self,net1,net2):
    
        single_write(net1, 1)

        result = []
        for i in range(50):
            val=analog_read(net2)
            result.append(val)
        
        print(result)
        val = sum(result)/len(result)

        print(val)
        single_write(net1, 0)

        return round(val)

    def Resistance_value_test(self,net1,net2,value,tolerance):
        flag = False
        tolerance=tolerance/100
        single_write(net1, 1)

        result = []
        for i in range(50):
            val=analog_read(net2)
            result.append(val)
        
        print(result)
        val = sum(result)/len(result)

        print(val)
        single_write(net1, 0)

        mesured_res = round(val)
        if value < 3200:
            lower_bound = value - (tolerance*value)
            higher_bound = value + (tolerance*value)
        else:
            lower_bound = value - (tolerance*value)
            higher_bound = value + 5

        
        if lower_bound <= mesured_res <=higher_bound :
            flag = True
            print(f"valid resistance found:{value} ")


        return flag

 
    def Diode_Orientation(self,Net1,Net2):
        flag = False
        single_write(Net1, 1)
        status=single_read(Net2)
        single_write(Net1, 0)

        single_write(Net2, 1)
        status1=single_read(Net1)
        single_write(Net2, 0)

        if(status==1 and status1==0 ):
            print("correct orienrtation")
            flag = True
        elif(status==0 and status1==1 ):
            print("wrong orientation ")
            flag = False
        elif(status==1 and status1==1 ):
            print("Short Diode")
            flag = False
        else:
            print("open diode connection")
            flag = False
        
        return flag

#---------------------------------------------------------------------------------------------------------------------------
# if __name__=='__main__':

#     CAN_configuration()
#-------------------------------------------Diode testing--------------------------------------------------------------------------------
    # comptest = ComponentTest()
    # comptest.Diode_Orientation(1,3)
#----------------------------------------voltage mesurement-----------------------------------------------------------------
    # comptest = ComponentTest()

    # voltage = comptest.voltage_test(3)

    # print(f"voltage:{voltage}")
#---------------------------------------------capacitance_value_test--------------------------------------------------------

    # comptest = ComponentTest()

    # capacitance_val_flag =comptest.capacitance_value_test(1,3,158,0.04)

#--------------------------------------------------Resistance_value_test---------------------------------------------------

    # comptest = ComponentTest()

    # resitance_val_flag =comptest.Resistance_value_test(1,3,3774,0.01)

#--------------------------------------------------Resistance_value_learn---------------------------------------------------
    
    ''' 
    0    ohm  3822 
    120  ohm  3774
    150  ohm  3760
    220  ohm  3726
    3.3k ohm  2856
    6.8k ohm  2284
    10k  ohm  2004
    16k  ohm  1475
    22k  ohm  1303
    '''
    
    # comptest = ComponentTest()

    # resitance_val =comptest.Resistance_value_learn(1,3)

    # print(resitance_val)

#--------------------------------------------capacitance_value_learn---------------------------------------------------------
    # charging_time,flag = comptest.capacitance_value_learn(2,4)

    # if flag == True:
    #     print(f" charging_time us:{charging_time}")
    # else:
    #     print("No Valid Capcitor Found...")

#-----------------------------------------------------------------------------------------------------
