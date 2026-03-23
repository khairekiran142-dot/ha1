global state_machine
global state_machine_flag
global bck_to_login
global KT_login
global login_flag
global ch_b
global cont
global sh_pt
global sh_gpt
global s_t
global op_c
global p_s
global B_learn

global connector_y_n
global lk_y_n
global ch_y_n

global onpass_on_off
global buzz_on_off
global rejection_bin
global ext_pt_on_off
global cut_on_off
global lbl_y_n
global no_of_lbl
global bar_y_n
global two_stage_y_n
global Leak_on_off
global All_Error_yn,All_circuits_yn
global External_Interface_yn
global Auto_Mode_yn
global no_1
global no_2
global no_3
global gbl_set
global lrn_hrn
global lrn_2_hrn
global cutting_import
global clr_table
global no_of_labels

global diag_page_flag
global cable_change_flag
global combo_click
global op_no
global user_1,user_1_pw
global user_2,user_2_pw
global username
global Global_Settings_File
global grp_id
global admin_loginflag

Global_Settings_File=[]
admin_loginflag=0
login_flag=0
KT_login=0
user_1=''
user_1_pw=''
user_2=''
user_2_pw=''
username=''
combo_click=0
cable_change_flag=0
diag_page_flag=0

no_of_labels=1
lrn_hrn=1
lrn_2_hrn=1
cutting_import=1
clr_table=1
gbl_set=1
no_1=1
no_2=1
no_3=1
Auto_Mode_yn=1
External_Interface_yn=1
All_Error_yn=1
All_circuits_yn=0
Leak_on_off=1
onpass_on_off=1
buzz_on_off=1
rejection_bin = 1
cut_on_off=1
ext_pt_on_off=1
lbl_y_n=1
no_of_lbl=1
bar_y_n=1
two_stage_y_n=1

connector_y_n=1
lk_y_n=1
ch_y_n=1
B_learn=1
ch_b=1
cont=1
sh_pt=1
sh_gpt=1
s_t=1
op_c=1
p_s=1

state_machine=111
state_machine_flag=1
bck_to_login=0

global lst 
global error_bit
global clear_bit
global prevCon_lastPin
global error_msg 
global CT_pins
global HW_pins
#in validation 
lst = []
error_bit = 0
prevCon_lastPin = 0
prevCon_lastPin1 = 0
error_msg = ""

#in import Excel 
clear_bit = 0
CT_pins = []
HW_pins = []

#in card not sequential
currentCard = None

#Constants
GROUP_DATA_SIZE = 200
desktopPath = "/home/pi/Desktop"

lrn_progress = 0
progress_dialog = None
progress_bar = None