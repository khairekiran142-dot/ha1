import global_var as GV
import sys
sys.path.insert(1, '/home/pi/Desktop/.HA_Editor/code/tester_files')
import global_test_var as GV1
'''
Validation function added to validate IO import data in group library
'''

class Validate_fun:

    def validate(self, lst, connName:str, pinType:str):

        GV.lst.clear()

        # checking for empty list(empty excel file)
        if lst == []:
            GV.error_bit = 1
            GV.error_msg = f"Empty excel file"
            return 0
            
        """ = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
                    Used to detect number grater than 10000 and validate invalid data types(valid data type 'int') 
            = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
        """
        for i in range(len(lst)):
            if lst[i] != []:
                pass
            else:
                GV.error_bit = 1
                GV.error_msg = f"Empty cell {i}"
                return 0
                
        for i in range(len(lst)):
            if type(lst[i]) == int or type(lst[i]) == float:  
                if lst[i] <= GV1.total_point:
                    pass
                else:
                    GV.error_bit = 1
                    GV.error_msg = f"Value out of range : {int(lst[i])}"
                    return 0
            else:
                GV.error_bit = 1
                GV.error_msg = f"""{pinType}: Invalid datatype '{lst[i]}' 
                required integer."""
                return 0
        
        """ = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
                                            Used for duplicate present or not 
            = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =
        """                    
        
        temp_lst = []
        duplicate_pin = []
        for i in range(len(lst)):
            # for j in range(len(lst[i])):
            temp_lst.append(lst[i])
            set1 = set(temp_lst)
            if lst.count(lst[i]) > 1:
                duplicate_pin.append(lst[i])
                set2 = set(duplicate_pin)
                duplicate_pin = list(set2)
                duplicate_pin = [int(x) for x in duplicate_pin]

                # duplicate = "Duplicate value present"  # [f"{x} times
                #  {temp_lst.count(x)}" for x in temp_lst if temp_lst.count(x) > 1]
                # set0 = set(duplicate_lst)

        if len(set1) != len(temp_lst):
            GV.error_bit = 1
            GV.error_msg = f"Duplicate value present in {pinType} : {duplicate_pin}"
            print(GV.error_msg)
            return 0
        
        # Used to sort in ascending ordersss
        for i in sorted(lst):
            GV.lst.append(i)
        
        # GV.error_bit == 0
        # return GV.lst

    # def seq_validation(self, lst):
        
        # if pinType == "Continuty point":
        #     prev_pin = lst[0]
        #     for i in lst:
        #         if i == lst[0]:
        #             continue
        #         if i == prev_pin+1:
        #             prev_pin += 1
        #         else:
        #             GV.error_bit=1
        #             GV.error_msg=f"{pinType} Not sequencial {int(prev_pin)}-{int(i)}"
        #             break
        
        print('Valid')
    

    def validate_table(self, tableData: list, pinName: str, totalPoints: int) -> list or int:
        try:
            # print(f"In validate_table : {tableData}")
            hw_points = []
            ct_points = []
            for i in range(len(tableData)):
                hw_points.append(tableData[i][2])
                ct_points.append(tableData[i][3])

            if len(hw_points) != totalPoints and len(hw_points) != totalPoints:
                GV.error_bit = 1
                GV.error_msg = "Check for empty cells"
                return 0

            x = self.validate(hw_points, pinName,"Hardware Pin")    
            if x == 0:
                return 0      
            x = self.validate(hw_points, pinName,"Software Pin")
            if x == 0:
                return 0
        except TypeError:
            pass   
