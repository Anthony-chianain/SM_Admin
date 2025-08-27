
# Copyright 2024 Nkwain Anthony Chianain.
# Licensed under the End-User License Agreement (EULA), Version 1.0 (the "License"),
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License terms and conditions at

# http://127.0.0.1:8000//batomansite/licenses/termsconditionv1/ or thony.pythonanywhere.com/batomansite/licenses/termsconditionv1/

# This is part of batoman.
# This Software is for use: Unless required by applicable law or agreed to in writing, you are not allowed to redistribute and/or modify.
# batoman is distributed in the hope that it is useful and helpful.
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

login_screen = """
<InitialWindow>:
    _password: _password
    _user_id: _user_id
    MDBoxLayout:
        md_bg_color: [50/255, 150/255, 120/255, 1]
        MDScrollView:

            MDGridLayout:
                cols: 1
                spacing: '20dp'
                padding: '12dp'
                MDBoxLayout:
                    orientation: 'vertical'
                    adaptive_height: True
                    spacing: '10dp'
                    MDLabel:
                        text: root.wlcmelbeltxt #root.text
                        font_size:'12sp' #'13sp'
                        color: 'white'
                        adaptive_height: True
                        halign: 'center'
                
                    MDLabel:
                        text: root.schoolxgtxt #root.text
                        font_size:'25sp' #'13sp'
                        color: 'orange'
                        adaptive_height: True
                        halign: 'center'
                MDGridLayout:
                    cols: 2
                    spacing: '20dp'
                    
                            
                    MDGridLayout:
                        cols: 2
                        spacing: '20dp'#valign : 'middle' #this aligns text vertically in the middle of the label
                        MDGridLayout:
                            cols: 1
                            spacing: '20dp'
                            MDBoxLayout:
                                adaptive_height: True
                                MDTextField:
                                    id: _user_id
                                    hint_text: root._user_textfld
                                    mode: "round"
                            MDBoxLayout:
                                adaptive_height: True

                                MDTextField:
                                    id: _password
                                    hint_text: root.enternewpw
                                    password: True
                                    mode: "round"
                                MDIconButton:
                                    icon: "eye-off"
                                    pos_hint: {"center_y": .5}
                                    #pos: text_field.width - self.width + dp(8), 0
                                    theme_text_color: "Hint"
                                    on_release:
                                        self.icon = "eye" if self.icon == "eye-off" else "eye-off"
                                        _password.password = False if  _password.password is True else True
                            MDBoxLayout:
                                orientation: 'horizontal'
                                adaptive_height: True
                                spacing: '10dp'    

                                MDRoundFlatButton:
                                    text: root.loginbtntext
                                    theme_text_color: "Custom"
                                    text_color: "white"   
                                    #disabled: root.disablebtn  
                                    on_release: root.login_validation2()

                                #MDRoundFlatButton:
                                #    text: "root.forgotpwdbtntext  "
                                #    theme_text_color: "Custom"
                                #    text_color: "white"   
                                #    #on_release: root.forgot_pwd_view()



                            MDLabel:
                                text: root.term_ug_stxt #root.text
                                font_size:'12sp' #'13sp'
                                color: 'white'
                                adaptive_height: True
                             

                        MDGridLayout:
                            cols: 1
                            spacing: '20dp'  
                            MDLabel:
                                text: root.locationtxt #root.text
                                font_size:'12sp' #'13sp'
                                color: 'white'
                                adaptive_height: True
                                halign: 'center'
                            MDLabel:
                                text: root.aschlnametxt #root.text
                                font_size:'35sp' #'13sp'
                                color: 'blue'
                                adaptive_height: True
                                halign: 'center'
                               
                                font_style: 'H3'

                            MDLabel:
                                text: root.schoolmoto #root.text
                                font_size:'12sp' #'13sp'
                                color: 'white'
                                adaptive_height: True
                                halign: 'center'
            """
home_kv_string = """
<SchoolMenuHeader>
    orientation: 'vertical'
    adaptive_size: True
    padding: '4dp'

    MDBoxLayout:
        spacing: '12dp'
        adaptive_size: True

        MDIconButton:
            icon: "school"
            pos_hint: {"center_y": .5}
        MDLabel:
            text: root.school_menu_header
            adaptive_size: True
            pos_hint: {"center_y": .5}
<ThreeAvatarClassList>
    text: root._text 
    secondary_text: root.s_text
    tertiary_text: root.t_text

    ImageLeftWidget:
        source: root.image_source

<NotificationClassList>
    text: root.text 
    secondary_text: root.s_text
    tertiary_text: root.t_text
    on_release: root.details(self)
    ImageLeftWidget:
        source: root.photo

<WriteNotes>
    _ntitle_id: _ntitle_id
    _nbode_id: _nbode_id
    _send_as_advert_btn_id: _send_as_advert_btn_id
    _note_photo_btn_id: _note_photo_btn_id
    orientation: 'vertical'
    size_hint: 1, None
    adaptive_height: True
    elevation: dp(8)
    radius: dp(24)
    padding: dp(12)
    spacing: dp(22)

    MDTextButton: 
        text: root.list_ntes_btn_txt
        theme_text_color: "Custom"
        text_color: "blue"
        padding: dp(22)
        pos_hint: {"center_x": .5, "center_y": .5}
        on_release: root.list_notes_callbackk(self)

    MDTextField:
        id: _ntitle_id
        hint_text: root.tltl_hnt_t
        max_text_length: 100
        font_size: root.tchar_font_size
        text_color_normal: [50/255, 150/255, 120/255, 1]
        size_hint_x: .6
        mode: 'rectangle'

    MDTextField:
        id: _nbode_id
        hint_text: root.bdy_nte_hnt_t
        multiline: True
        font_size: root.bchar_font_size
        text_color_focus: "black"
        mode: 'fill'
        size_hint_x: .6
        max_height: "500"
        text_color_normal: "black"
    
    MDTextButton: 
        id: _note_photo_btn_id
        text: root.note_photo_btn_txt
        theme_text_color: "Custom"
        text_color: "blue"
        on_release: root.open_advert_photo_filemager(self)

    MDBoxLayout:
        orientation: 'horizontal'
        adaptive_height: True
        spacing: '5dp'
        padding: "4dp"
        MDIconButton:
            icon: 'format-font-size-increase'
            icon_size: "17sp"
            pos_hint: {'center_x': 0.5, 'center_y': 0.1}
            theme_icon_color: 'Custom'
            icon_color: 'black'
            on_release: root.font_size_callback(self)
        MDIconButton:
            icon: 'format-font-size-increase'
            icon_size: "17sp"
            pos_hint: {'center_x': 0.5, 'center_y': 0.1}
            theme_icon_color: 'Custom'
            icon_color: 'red'
            on_release: root.inidelete_note(self)  
        MDIconButton:
            icon: 'file-pdf-box'
            icon_size: "27sp"
            pos_hint: {'center_x': 0.5, 'center_y': 0.1}
            theme_icon_color: 'Custom'
            icon_color: 'black'
            on_release: root.convNotesToPdf(self)
        MDIconButton:
            icon: 'content-save'
            icon_size: "27sp"
            pos_hint: {'center_x': 0.5, 'center_y': 0.1}
            theme_icon_color: 'Custom'
            icon_color: 'black'
            on_release: root.add_notes(self) 
        MDIconButton:
            icon: "notebook-edit"
            icon_size: "17sp"
            pos_hint: {'center_x': 0.5, 'center_y': 0.1}
            theme_icon_color: 'Custom'
            icon_color: 'black'
            on_release: root.change_note_type(self)
        MDIconButton:
            icon: "folder"
            icon_size: "17sp"
            pos_hint: {'center_x': 0.5, 'center_y': 0.1}
            theme_icon_color: 'Custom'
            icon_color: 'black'
            on_release: root.open_table_filemager(self)
                                
    
    MDTextButton:
        id: _send_as_advert_btn_id
        text: root.send_as_advertbtn_txt
        theme_text_color: "Custom"
        text_color: "blue"
        on_release: root.inisend_advert(self)
    

<WriteNotification>
    _notitficatn_titlt_id: _notitficatn_titlt_id
    _notitficatn_body_id: _notitficatn_body_id

    orientation: 'vertical'
    size_hint: 1, None
    adaptive_height: True
    elevation: dp(3)
    radius: dp(24)
    padding: dp(12)
    spacing: dp(18)
    #MDBoxLayout:
    MDLabel:
        text: root.write_notifi_lbl_txt
        halign: 'center'
        font_size: '25sp'
        theme_text_color: 'Custom'
        text_color: 'black'
        adaptive_height: True
    MDTextField:
        id: _notitficatn_titlt_id
        hint_text: root.field_title_lbl_txt
        max_text_length: 100
        font_size: root.tchar_font_size
        text_color_normal: [50/255, 150/255, 120/255, 240/255]
        size_hint_x: .6
        mode: 'rectangle'
    MDTextField:
        id: _notitficatn_body_id
        hint_text: root.value_type_body_lbl_txt
        max_text_length: 5000
        multiline: True
        font_size: root.bchar_font_size
        text_color_focus: "black"
        mode: 'fill'
        size_hint_x: .6
        max_height: "500dp"
        text_color_normal: "black"
                        
    MDTextButton:
        id: _noti_audc_btn_id
        text: root.choose_notifi_audience_btn_text
        size_hint_x: .6
        pos_hint: {"center_x": .5}
        on_release: root.choose_notification_audient_view(self)
    MDTextButton:
        id: _noti_status_btn_id
        text: root.choose_notifi_status
        size_hint_x: .6
        pos_hint: {"center_x": .5}
        on_release: root.choose_notification_status_view(self)
    MDIconButton:
        id: _send_notif_btn_id
        icon: 'send'
        pos_hint: {'center_x': 0.9, 'center_y': 0.1}
        theme_icon_color: 'Custom'
        icon_color: 'blue'
        on_release: root.send_notification_view(self)
    MDLabel:
        text: root.progressing_lbl_txt
        halign: 'center'
        font_size: '25sp'
        theme_text_color: 'Custom'
        text_color: 'green'
        adaptive_height: True
                    
<Register_Student>
    _studentfname_id:  _studentfname_id
    _studentlname_id: _studentlname_id
    _sudent_health_id: _sudent_health_id
    _stdt_dob_id: _stdt_dob_id
    _std_pob_id: _std_pob_id
    _fthr_name_id: _fthr_name_id
    _fthr_occptn_id: _fthr_occptn_id
    _fthr_cntct_id: _fthr_cntct_id
    _mthr_name_id: _mthr_name_id
    _mthr_occptn_id: _mthr_occptn_id
    _mthr_cntct_id: _mthr_cntct_id
    _residce_id: _residce_id
    _student_sex_id: _student_sex_id
    _varse_opt_btn_id: _varse_opt_btn_id
    _istrfr_btn_id: _istrfr_btn_id
    _reasonftrfr_id: _reasonftrfr_id
    _other_info_id: _other_info_id
    orientation: 'vertical'
    size_hint: 1, None
    adaptive_height: True
    elevation: dp(3)
    radius: dp(24)
    padding: dp(12)
    spacing: dp(22)
    MDLabel:
        text: root.s_f_name_lbl
        theme_text_color: "Custom"
        text_color: 'green'
        adaptive_width: True      
    MDTextField:
        id: _studentfname_id
        hint_text: root.s_f_name_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black" 
        mode: "rectangle"
                
    MDLabel:
        text: root.s_l_name_lbl
        theme_text_color: "Custom"
        text_color: 'green'
        adaptive_width: True

    MDTextField:
        id: _studentlname_id 
        hint_text: root.s_l_name_lbl
        size_hint_x: .5 
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"
                
    MDLabel:
        text: root.shealth_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'   
    MDTextField:
        id: _sudent_health_id
        hint_text: root.shealth_lbl
        size_hint_x: .5 
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle" 
                
    MDLabel:
        text: root.sdob_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _stdt_dob_id
        hint_text: root.sdob_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"
                                        
    MDLabel:
        text: root.place_ob_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _std_pob_id
        hint_text: root.place_ob_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"

    MDLabel:
        text: root.sfathername_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _fthr_name_id 
        hint_text: root.sfathername_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"    
        
    MDLabel:
        text: root.sfatheroccupatn_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green' 
    MDTextField:
        id: _fthr_occptn_id
        hint_text: root.sfatheroccupatn_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"
                
    MDLabel:
        text: root.sfathercontact_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _fthr_cntct_id
        hint_text: root.sfathercontact_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"
            
    MDLabel:
        text: root.smothername_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'   
    MDTextField:
        id: _mthr_name_id
        hint_text: root.smothername_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"
                
    MDLabel:
        text: root.smotheroccupatn_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green' 
    MDTextField:
        id: _mthr_occptn_id
        hint_text: root.smotheroccupatn_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        text_color_normal: "black"
        mode: "rectangle"

    MDLabel:
        text: root.smothercontact_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _mthr_cntct_id
        hint_text: root.smothercontact_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        mode: "rectangle"

    MDLabel:
        text: root.sresidence_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _residce_id
        hint_text: root.sresidence_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        mode: "rectangle"    
    MDLabel:
        text: root.series_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _varse_opt_btn_id
        hint_text: root.varse_opt_fld_txt_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        hint_text_color_normal: "black"
        mode: "rectangle"  
    MDLabel:
        text: root.sistransfercase_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextButton:
        id: _istrfr_btn_id
        text: root.istransfer_case_btn_txt
        theme_text_color: "Custom"
        text_color: "blue"
        on_release: root.show_tranfercase(self)
                
    MDLabel:
        text: root.sreasonsons_fortransr_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'    
    MDTextField:
        id: _reasonftrfr_id
        hint_text: root.seasonsons_fortransr_txt_box
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'green'
        mode: "rectangle"
        hint_text_color_normal: "black"
        disabled: root.reasontranfrdisabled
    MDLabel:
        text: root.other_info_fld_txt_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextField:
        id: _other_info_id
        hint_text: root.other_info_fld_txt_lbl
        size_hint_x: .5
        pos_hint: {"center_x": .3}
        max_text_length: 50
        line_color_normal: "black"
        line_color_focus: 'black'
        hint_text_color_normal: "black"
        mode: "rectangle"  
    MDLabel:
        text: root.ssex_lbl
        adaptive_width: True
        theme_text_color: "Custom"
        text_color: 'green'
    MDTextButton:
        id: _student_sex_id
        text: root.gender
        theme_text_color: "Custom"
        text_color: "blue"
        on_release: root.show_gender(self)
        
    MDTextButton:
        text: root.cschool
        halign: 'center'
        theme_text_color: "Custom"
        text_color: 'blue'
        font_size: sp(20)
        on_release: root.show_school_table(self)
        
    MDTextButton:
        text: root.ctable
        theme_text_color: "Custom"
        text_color: 'blue'
        halign: 'center'
        on_release: root.show_class_table(self)
                
    MDLabel:
        text: root.adm_num_std_reg_frm
        theme_text_color: "Custom"
        text_color: 'green'
                                                
    MDRaisedButton:
        text: root.regist_std_btn_txt
        pos_hint: {"center_x": .5, "center_y": .5}
        on_release: root.ini_insert_into_students_table(self)


<StudentClassView>
    text: root.f_name+" "+root.l_name
    secondary_text: root.student_series
    tertiary_text: root.student_id
    on_release: root.student_details(self)
    ImageLeftWidget:
        source: root.photo

<NotesList>
    text: root._text
    secondary_text: root.s_text

<OneLineListTaskList>
    text: root._text
        
<HomeWindow>:
    _home_box_lyt: _home_box_lyt
    _search_stdt: _search_stdt
    _left_tr_box: _left_tr_box
    _righ_tr_box: _righ_tr_box
    MDBoxLayout:
        orientation: "vertical"

        MDTopAppBar:
            title: root.scrn_ttle_txt
            md_bg_color: [50/255, 150/255, 120/255, 1]
            pos_hint: {"top": 1}
            elevation: dp(4)
            left_action_items: [["arrow-left", lambda x: root.display_home_view(x)]] #.show_menu()
            right_action_items: [["school", lambda x: root.display_home_view(x)], ["cloud-upload", lambda x: root.listnotification_view(x)], ["logout", lambda x: root.display_home_view(x)], ["dots-vertical", lambda x: root.show_menu(x)]] #["table", lambda x: root.set_table_cols(x)], 

        MDBoxLayout:
            orientation: "horizontal" 
            size_hint: 1, .15
            padding: ('20dp', '20dp', '20dp', '20dp')
            spacing: '10dp'
            md_bg_color: [50/255, 140/255, 120/255, 1]
         
            MDIconButton:
                icon: "menu"
                pos_hint: {"center_y": .5}
                on_release: root.show_menu(self)   

            MDIconButton:
                id: _refresh_dada_id
                icon: "refresh"
                pos_hint: {"center_y": .5}
                on_release: root.reload_web_data(self)

            
            
            
            MDRaisedButton:
                id: spinner_id
                text: root.src_by_txt
                adaptive_height: True
                adaptive_width: True
                halign: 'center'
                font_size: '10sp'
                theme_text_color: "Custom"
                text_color: 'blue'
                on_release: root.show_search_field(self)
            MDTextField:
                id: _search_stdt
                hint_text: root.scr_a_copy
                multiline: False
                font_size: root.gen_font_size
                mode: 'fill'
                fill_color: 0, 0, 0, .4
                max_text_length: 20
                #line_color_normal: root.line_color
                #hint_text_color_normal: root.hinttextcolor
                line_color_focus: 'green'
                #icon_right: 'magnify'
                on_text: root.search_student_view(self.text, True)
            MDIconButton:
                id:_search_student_btn_id
                icon: 'magnify'
                halign: 'center'
                on_release: root.search_student_web(self)

            MDLabel:
                text: root.school_nametxt[:40]
                font_size:'22sp' #'13sp'
                color: 'pink'
                adaptive_height: True
                adaptive_width: True
                halign: 'right'

            MDLabel:
                text: root.school_moto_txt 
                font_size:'9sp' #'13sp'
                color: 'purple'
                adaptive_height: True
                adaptive_width: True
                halign: 'right'



        
        MDGridLayout:
            cols: 3
            MDBoxLayout:
                orientation: "vertical"
                size_hint_x: .2
                md_bg_color: [50/255, 150/255, 120/255, 1]
                padding: "2dp"
                spacing: "2dp"
                MDScrollView:
                    MDBoxLayout:
                        id: _left_tr_box
                        orientation: "vertical"
                        spacing: "2dp"
                        adaptive_height: True
                
            MDBoxLayout:
                orientation: "vertical"
                size_hint_x: .6
                padding: "8dp"
                md_bg_color: "white"
                #adaptive_height: True

                RecycleView:
                    id: _home_box_lyt
                    key_viewclass: 'viewclass'
                    key_size: 'height'


                    RecycleBoxLayout:
                        padding: dp(10)
                        default_size: None, dp(48)
                        default_size_hint: 1, None
                        size_hint_y: None
                        height: self.minimum_height
                        orientation: 'vertical'
                        padding: "24dp"
                        spacing: "30dp"
            MDBoxLayout:
                orientation: 'vertical'
                md_bg_color: [238/255, 233/255, 238/255, 1]
                size_hint: .2, 1
                padding: "2dp"
                spacing: "2dp"
                MDScrollView:
                    MDBoxLayout:
                        id: _righ_tr_box
                        orientation: "vertical"
                        spacing: "2dp"
                        adaptive_height: True
"""

from kivy.config import Config  #have to be set at the top (the import is not needed when building config, is in the mainApp)
from os.path import exists
from kivy.app import App
from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager

from kivy.clock import Clock
from kivy.logger import Logger, logging
import threading
from kivy.clock import mainthread
import certifi
import os
os.environ['SSl_CERT_FILE'] = certifi.where()

import sys
import os
import uuid
import urllib
import requests
import math
import re
import csv
from fpdf import FPDF
import pathlib
from kivy.app import App
from kivymd.uix.screen import MDScreen
from kivy.lang import Builder 
from kivy.properties import StringProperty, ObjectProperty, NumericProperty, BooleanProperty, ListProperty
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivy.clock import Clock
from kivy.utils import platform
from kivy.core.audio import SoundLoader
from kivy.logger import Logger
from kivy.clock import mainthread
from kivy.metrics import sp, dp
from kivymd.toast import toast
from android_storage import SharedStorage
from kivymd.uix.filemanager import MDFileManager
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRoundFlatButton, MDIconButton, MDRaisedButton, MDTextButton
from kivymd.toast import toast
from kivymd.uix.menu import MDDropdownMenu
from kivy.uix.modalview import ModalView
from kivy.network.urlrequest import UrlRequest
from kivymd.uix.list import ThreeLineAvatarListItem, OneLineListItem, TwoLineListItem
from requests_toolbelt.multipart.encoder import MultipartEncoder
import sqlite3 as sql
from datetime import datetime
from kivy.uix.image import Image
class MysqlDatabase: 
    def __init__(self, *args, **kwargs):
        user_data_dir = os.path.join(os.getenv("LOCALAPPDATA"), 'SMAdmin/btm/_sm/')
        if not os.path.exists(user_data_dir):
            os.makedirs(user_data_dir)

        db_source_path = os.path.join(self.resourse_path(user_data_dir), "admn_tbsms.db")
        self.db_target_path = os.path.join(user_data_dir, "admn_tbsms.db")

        #if not os.path.exists(db_target_path):
        #    shutil.copy(db_source_path, db_target_path)
            
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
            

    def get_config_value(self, name):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
        self.cursor = self.mydb.cursor()
        query = f"SELECT c_name, c_value FROM config where c_name = '{name}'"

        try:
            self.cursor.execute(query)
            stdts = self.cursor.fetchone()
            self.mydb.close()
            return stdts[1]
       
        except Exception:
            return None
        
    def set_config(self, name, value):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
        self.cursor = self.mydb.cursor()
        querry = f"UPDATE config SET c_value = '{str(value)}' WHERE c_name = '{name}';"
        self.cursor.execute(querry)
        self.mydb.commit()
        self.mydb.close()

        return 1
    def inmsert_into_notes(self, ntitle, nbody, current_user="0000", notesType="plain", other_info = ''):
        #tel, e_name, e_last_name, email, password ) VALUES ('0000', 'default', ' ', 'default@gmail.com', '0000'
        prd = 'AM'
        time = datetime.now()

        minute = time.minute
        hour = time.hour
        day = time.day
        month = time.month
        year = time.year

        if int(hour) < 12:
            prd = 'AM'
        else:
            prd = 'PM'

        ctime = f"{year}/{month}/{day}    {hour}:{minute} {prd}"

        self.mydb = sql.connect(self.resourse_path(self.db_target_path))

        self.cursor = self.mydb.cursor()
        #saca
        querry = f"INSERT INTO note  ( ntitle, nbody, nuser, created_on, ntype,  otherinfo ) VALUES ('{str(ntitle)}', '{str(nbody)}', '{current_user}', '{ctime}', '{notesType}', '{other_info}' );"
        self.cursor.execute(querry)
        self.mydb.commit()
        self.mydb.close()
    
    def querry_data_all(self, table, columns):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))

        self.cursor = self.mydb.cursor()
        query = f'SELECT {columns} FROM {table}'
        self.cursor.execute(query)
        stdts = self.cursor.fetchall()
        self.mydb.close()

        return list(stdts)
    
    def querry_table_data(self, table, columns, condition):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))

        self.cursor = self.mydb.cursor()
        query = f'SELECT {columns} FROM {table} WHERE {condition}'
        self.cursor.execute(query)
        stdts = self.cursor.fetchall()
        self.mydb.close()

        return list(stdts)
    
    def insert_into_table(self, table: str, fields: str, values: str):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))

        self.cursor = self.mydb.cursor()
        querry = f"INSERT INTO {table} ({fields}) VALUES ({values});"
        self.cursor.execute(querry)
        self.mydb.commit()
        self.mydb.close()
    
    def update_row(self, table, column, value, key, key_value):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))

        try:
            self.cursor = self.mydb.cursor()
            querry = f"UPDATE {table} SET {column} = '{str(value)}' WHERE {key} = '{key_value}';"
            self.cursor.execute(querry)
            self.mydb.commit()
            self.mydb.close()

            return 1
        
        except Exception:
            return 0

    def query_single_row(self, table, columns, condition):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
        self.cursor = self.mydb.cursor()
        query = f'SELECT {columns} FROM {table} WHERE {condition}'
        self.cursor.execute(query)
        stdts = self.cursor.fetchone()
        self.mydb.close()

        return stdts
    
    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)
    
    def update_table_row(self, table, column_val, condition):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
        self.cursor = self.mydb.cursor()
    
        querry = f"UPDATE {table} SET {column_val} WHERE {condition};"
        self.cursor.execute(querry)

        self.mydb.commit()
        self.mydb.close()

        return True
    
    def delete_rows(self, table, column, value):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
        try:
            self.cursor = self.mydb.cursor()
            querry = f"DELETE FROM {table} WHERE {column} = '{value}'"
            self.cursor.execute(querry)
            self.mydb.commit()
            self.mydb.close()

            return True
        except Exception:
            return False
    
    def delete_all_table_data(self, table):
        self.mydb = sql.connect(self.resourse_path(self.db_target_path))
        try:
            self.cursor = self.mydb.cursor()
            querry = f"DELETE FROM {table}"
            self.cursor.execute(querry)
            self.mydb.commit()
            self.mydb.close()
        except Exception:
            return False


term_ug_stxt = "Terms of use here"
class InitialWindow(MDScreen):
    
    #Builder.load_file('CreateStore/initial_mobile.kv')
    manager = ObjectProperty(None)
    wlcmelbeltxt = StringProperty()
    schoolxgtxt = StringProperty()
    _user_textfld = StringProperty()
    enternewpw = StringProperty()
    loginbtntext = StringProperty()
    wrong_credential_eer_mssg = StringProperty()
    volume_slider_value = NumericProperty(0)
    term_ug_stxt = StringProperty("")
    locationtxt = StringProperty('')
    aschlnametxt = StringProperty('')
    schoolmoto = StringProperty()
    not_admin_error = StringProperty()
    number = StringProperty()
    num = StringProperty()
    pwd = StringProperty()
    access_tok = StringProperty()
    apikey2 = StringProperty()
    refresh_tok = StringProperty()
    progress_message2 = StringProperty()
    all_field_err_txt = StringProperty()
    value_err_txt = StringProperty()

    def on_enter(self, *args):
        self.db = MysqlDatabase()
  
        self.countrycode = "+237"
        user_data_dir = os.path.join(os.getenv("LOCALAPPDATA"), 'SMAdmin/btm/_sm/')
        if not os.path.exists(user_data_dir):
            os.makedirs(user_data_dir)
        db_source_path = os.path.join(self.resourse_path(user_data_dir), "admn_tbsms.db")
        self.db_target_path = os.path.join(user_data_dir, "admn_tbsms.db")

        #if not os.path.exists(db_target_path):
        #    shutil.copy(db_source_path, db_target_path)
            
        self.conn = sql.connect(self.resourse_path(self.db_target_path))
        self.create_tables()
        self.set_config()

        self.success_sound = SoundLoader.load(self.resourse_path("assets/sounds/notessavebtn.wav"))
        self.failure_sound = SoundLoader.load(self.resourse_path("assets/sounds/errorbtn1.wav"))
        self.req_sound = SoundLoader.load(self.resourse_path("assets/sounds/req_sound.wav"))
        self.can_continue_using = False
        self.language = "str(self.db.get_config_value('language'))"

    
        self.get_vals()

    def get_vals(self):
        self.term_ug_stxt = term_ug_stxt
        self.locationtxt = self.db.get_config_value('admin_school_location')
        self.aschlnametxt = self.db.get_config_value('admin_school_name')
        self.schoolmoto = self.db.get_config_value('admin_school_moto')
        try:
            self.current_volume_slider_value = self.db.get_config_value('sound_volume')
            self.volume_slider_value = math.ceil(float(self.db.get_config_value('sound_volume')) * 100)
            self.apikey2 = self.db.get_config_value("apik")
            self.num = self.db.get_config_value("authenticated_user_id")
        except Exception:
            self.current_volume_slider_value = '30'
            self.volume_slider_value = 30

        self.schoolxgtxt = ''
       
        if self.language == 'Français':
            self.wlcmelbeltxt = "Bienvenue"
            if self.schoolxgtxt != "":
                self.schoolxgtxt = "Pour configurer et utiliser l'Admin SM, vous devez être connecté depuis l'application centrale."
            self._user_textfld = "Identifiant utilisateur"
            self.enternewpw = "Mot de passe"
            self.loginbtntext = "Connexion"
            self.wrong_credential_eer_mssg = "Quelque chose s'est mal passé ! Veuillez réessayer."
            self.not_admin_error = "Remarque : Cette application est principalement destinée aux administrateurs scolaires ou aux enseignants chargés des tâches comptables."
       
        else:
            self.wlcmelbeltxt = "WELCOME"
            if self.schoolxgtxt != "":
                self.schoolxgtxt = "To configure and use the SM Admin, you need to be connected from the central appliation."
            self._user_textfld = "User id"
            self.enternewpw = "Password"
            self.loginbtntext = "Login"
            self.wrong_credential_eer_mssg = "Something went wrong! Please try again"
            self.not_admin_error = "Note: This application is mainly for school administrators or teachers assigned with accounting tasks"
         
            ########
            self.connection_err_msg = "Please check your internet connections"
            self.all_field_err_txt = "Enter both the User id (tel) and password"
            self.value_err_txt = "Your user id (tel) should either start with country code or not, but it should be valid"
    def play_requ_sonud(self):

        if self.req_sound:
            self.req_sound.volume = self.current_volume_slider_value
            self.req_sound.play()
        #except Exception:
        #    pass

    def play_succ_sound(self):
        #try:
        if self.success_sound:
            self.success_sound.volume = self.current_volume_slider_value
            self.success_sound.play()
        #except Exception:
        #    pass

    def play_fail_sound(self):
        if self.failure_sound:
            #try:
            self.failure_sound.volume = self.current_volume_slider_value
            self.failure_sound.play()
            #except Exception:
            #    pass

    def create_tables(self):
        create_configs = """CREATE TABLE IF NOT EXISTS config ( c_name VARCHAR(50) PRIMARY KEY,
            c_value TEXT NULL
            );"""
        create_school = """CREATE TABLE IF NOT EXISTS school( school_name VARCHAR(50) PRIMARY KEY);"""#department

        create_language = """CREATE TABLE IF NOT EXISTS language(sentest_id VARCHAR(50) PRIMARY KEY, 
                english TEXT NOT NULL,
                français TEXT NOT NULL,
                spanish TEXT NULL, 
                italiano TEXT NULL,
                chinese TEXT NULL);"""
        
        create_perceptSequence_langProccss = """CREATE TABLE IF NOT EXISTS perception_sequence (token_id VARCHAR(50) PRIMARY KEY, 
                token_text VARCHAR(50) NOT NULL,
                part_of_speach VARCHAR(50) NOT NULL,
                name_entity VARCHAR(50) NULL, 
                dependency VARCHAR(100) NULL,
                sequence_id VARCHAR(100) NULL,
                word_embedding VARCHAR(100) NULL,
                contextual_embedding VARCHAR(100) NULL,
                label VARCHAR(100) NULL,
                probability VARCHAR(100) NULL);"""  #part_of_speech_eg(noun, verb, adjective), name_entity (person, organisation),
#dependency_rel (subject, object), word_embedding (eg word2Vec), Contextual_embedding (eg BERT), label (eg sentiment, intern)
        
        create_emp = """CREATE TABLE IF NOT EXISTS employee(tel VARCHAR(20) PRIMARY KEY, 
                e_name VARCHAR(50) NOT NULL,
                last_name VARCHAR(50) NULL,
                function VARCHAR(50) NOT NULL, 
                email VARCHAR(100) DEFAULT ' ',
                can_view_and_genrte_report_crd INT DEFAULT 0,
                can_registr_stdt_reslts INT DEFAULT 0,
                can_add_student INT DEFAULT 0,
                can_rm_and_edit_student INT DEFAULT 0,
                can_add_emp INT DEFAULT 0,
                can_rm_and_edit_emp INT DEFAULT 0,
                can_gen_class_list INT DEFAULT 0,
                can_gen_class_form INT DEFAULT 0,
                can_end_skul_yr INT DEFAULT 0,
                can_edit_stdt_fees INT DEFAULT 0,
                is_head_of_school INT DEFAULT 0,
                other_info VARCHAR(250) NULL,
                password VARCHAR(50) NOT NULL, 
                bloged INT DEFAULT 0,
                Salary INT DEFAULT 0,
                contract_type VARCHAR(50) DEFAULT '',
                picture TEXT NULL,
                registered_on_web INT DEFAULT 0,
                gender VARCHAR(10) NULL,
                date_of_birth DATE NULL
                );"""
        
        
        create_note = """CREATE TABLE IF NOT EXISTS note(ntitle VARCHAR(100) PRIMARY KEY, 
            nbody TEXT NOT NULL, 
            nuser VARCHAR(20), 
            ntype VARCHAR(20),
            created_on VARCHAR(20),
            otherinfo VARCHAR(20) NULL,
            image TEXT NULL,
            FOREIGN KEY (nuser) REFERENCES employee(tel) ON DELETE CASCADE
            );"""
        
     
        create_student = """CREATE TABLE IF NOT EXISTS students(id VARCHAR(20) PRIMARY KEY,
            student_id VARCHAR(15) UNIQUE,
            first_name VARCHAR(100) NOT NULL,
            last_name VARCHAR(100) NOT NULL,
            health_situation VARCHAR(100) DEFAULT "",
            sex VARCHAR (6),
            date_of_birth VARCHAR (100),
            place_of_birth VARCHAR(100),
            father_name VARCHAR (100) NULL,
            father_occupation VARCHAR (100) NULL,
            mother_name VARCHAR (100) NULL,
            mother_occupation VARCHAR (100) NULL,
            father_contact CHAR(20) NULL,
            mother_contact CHAR(20) NULL,
            is_transfer_case SMALLINT NULL,
            reason_for_transfer VARCHAR(150) NULL,
            klass VARCHAR(30),
            student_series VARCHAR(50),
            date_of_adm VARCHAR (100),
            fees_paid VARCHAR(50),
            is_fee_completed SMALLINT,
            fees_owed VARCHAR(50),
            residence VARCHAR(50) NULL,
            admission_number SMALLINT NULL,
            picture TEXT NULL,
            blacklisted INT DEFAULT 0,
            FOREIGN KEY (klass) REFERENCES klass(class_id) ON DELETE CASCADE,
            FOREIGN KEY (student_series) REFERENCES series(s_name) on update set null on delete set null
        );"""


        create_csv_student = """CREATE TABLE IF NOT EXISTS csvstudents(id INT PRIMARY KEY,
            first_name VARCHAR(100) NOT NULL,
            last_name VARCHAR(100) NOT NULL,
            health_situation VARCHAR(100) NOT NULL,
            sex VARCHAR (6),
            date_of_birth DATE,
            place_of_birth VARCHAR(100),
            father_name VARCHAR (100) NULL,
            father_occupation VARCHAR (100) NULL,
            mother_name VARCHAR (100) NULL,
            mother_occupation VARCHAR (100) NULL,
            father_contact CHAR(20) NULL,
            mother_contact CHAR(20) NULL,
            is_transfer_case SMALLINT,
            reason_for_transfer VARCHAR(150) NULL,
            klass VARCHAR(30),
            student_series VARCHAR(50),
            date_of_adm DATE,
            fees_paid SMALLINT DEFAULT 0,
            is_fee_completed SMALLINT DEFAULT 0,
            Residents VARCHAR(50) NULL,
            other_infor TEXT NULL
        );"""

        create_student_blacklist = """create table IF NOT EXISTS student_blacklist(student_id VARCHAR(30), 
            student_name VARCHAR(100) NOT NULL,
            status VARCHAR(50),
            reasons VARCHAR(150),
            date DATE,
            picture TEXT NULL,
            PRIMARY KEY (student_id),
            FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
            );"""
        
        create_ex_student = """create table IF NOT EXISTS ex_student(student_id VARCHAR(30) PRIMARY KEY, 
            student_name VARCHAR(100) NOT NULL,
            sex VARCHAR (6),
            student_series VARCHAR(50),
            school VARCHAR(50),
            start_year int,
            end_year int,
            picture TEXT NULL
            
            );"""

        create_TchrSkulKlassSubj = """CREATE TABLE IF NOT EXISTS TchrSkulKlassSubj( id INT PRIMARY KEY,
            emp_id VARCHAR(20),
            emp_name VARCHAR(20) NULL,
            deptmt_id VARCHAR(50),
            klass_id VARCHAR(30),
            subj_id VARCHAR(50)
           
        );"""

        create_kb_entity = """CREATE TABLE IF NOT EXISTS kb_entity(entity_id INT PRIMARY KEY, 
                name TEXT,
                description TEXT);"""
        
        create_kb_artribute = """CREATE TABLE IF NOT EXISTS kb_artribute (attr_id INT PRIMARY KEY, 
                name TEXT,
                description TEXT);""" 
        
        create_kb_relationship = """CREATE TABLE IF NOT EXISTS kb_relationship(rel_id INT PRIMARY KEY, 
                name TEXT,
                description TEXT);"""
        create_kb_facts = """CREATE TABLE IF NOT EXISTS kb_facts(facts_id INT PRIMARY KEY, 
                entity_id INT,
                attribte_id INT,
                value TEXT,
                FOREIGN KEY (entity_id) REFERENCES kb_entity(entity_id) ON DELETE CASCADE,
                FOREIGN KEY (attribte_id) REFERENCES kb_artribute(attr_id) ON DELETE CASCADE
                );""" # 
        create_kb_rules = """CREATE TABLE IF NOT EXISTS kb_rules(rule_id INT PRIMARY KEY, 
                entecedent TEXT,
                consequent TEXT,
                description TEXT
 
                );"""
        create_kb_instance = """CREATE TABLE IF NOT EXISTS kb_instance(instance_id INT PRIMARY KEY, 
                entity_id INT,
                description TEXT,
                FOREIGN KEY (entity_id) REFERENCES kb_entity(entity_id) ON DELETE CASCADE
                );"""
        
        create_kb_taxonomies = """CREATE TABLE IF NOT EXISTS kb_taxonomies(taxonomies_id INT PRIMARY KEY, 
                parent_id INT,
                entity_id INT,
                FOREIGN KEY (entity_id) REFERENCES kb_entity(entity_id) ON DELETE CASCADE
                );""" # 
        
        create_knoledge_base = """CREATE TABLE IF NOT EXISTS knoledge_base(kb_id INT PRIMARY KEY, 
                entity_id INT,
                attribte_id INT,
                relationship_id INT,
                value TEXT,
                FOREIGN KEY (entity_id) REFERENCES kb_entity(entity_id) ON DELETE CASCADE,
                FOREIGN KEY (attribte_id) REFERENCES kb_artribute(attr_id) ON DELETE CASCADE,
                FOREIGN KEY (relationship_id) REFERENCES kb_relationship(rel_id) ON DELETE CASCADE
                );"""


        notifications = """CREATE TABLE IF NOT EXISTS notifications(notifi_id VARCHAR(50) PRIMARY KEY, 
                user_id VARCHAR(20),
                school_id VARCHAR(100),
                notification_title VARCHAR(150),
                notification_body TEXT,
                audience VARCHAR(30),
                status VARCHAR(30), 
                sent INT DEFAULT 0,
                image TEXT DEFAULT "",
                sent_date DATE,
                FOREIGN KEY (user_id) REFERENCES employee(tel) ON DELETE CASCADE
  
                );""" #status(like urgent, reminder), sent (made public)

    

        school_advert_info = """CREATE TABLE IF NOT EXISTS school_advert_info(advert_title VARCHAR(150) PRIMARY KEY, 
                advert_body TEXT,
                sent_date DATE
                );"""

        student_analises = """CREATE TABLE IF NOT EXISTS student_analises(id VARCHAR(50) PRIMARY KEY,
                student_id VARCHAR(15),
                sequence_results VARCHAR(150),
                term_position VARCHAR(150),
                academic_Warnings VARCHAR(150),
                hapennings VARCHAR(150),
                academic_credits VARCHAR(150),
                absenses TEXT,
                session VARCHAR(50),
                date DATE
            
            );"""

        student_subject_rank = """CREATE TABLE IF NOT EXISTS student_subject_rank(id VARCHAR(50) PRIMARY KEY,
                student_id VARCHAR(15),
                subject_id VARCHAR(50),
                subj_coef SMALLINT,
                sequence VARCHAR(50),
                term VARCHAR(50),
                student_avge_marks VARCHAR(150),
                rank SMALLINT,
                date DATE
              
            );"""
        
        fee_structure = """CREATE TABLE IF NOT EXISTS fee_structure( id VARCHAR(25) PRIMARY KEY,
            school_id VARCHAR(100),
            klass_id VARCHAR(15),
            registration_fee INT,
            school_fees INT,
            fee_description TEXT DEFAULT '',
            lastly_updated_date DATE
        );"""
        
        history_commands = """CREATE TABLE IF NOT EXISTS history_command(id INT PRIMARY KEY,
            admin_id VARCHAR(20),
            school VARCHAR(50),
            table_name VARCHAR(50),
            table_id VARCHAR(100),
            table_id_value VARCHAR(100) DEFAULT '',
            method VARCHAR(10),
            condition TEXT DEFAULT '',
            column_value TEXT DEFAULT '',
            created_date VARCHAR(50),
            expirecreated_date VARCHAR(50) DEFAULT '',
            command_named VARCHAR(50)
        );"""


        
        querry_list = [create_configs, create_school, create_language, create_perceptSequence_langProccss, create_emp, create_note, create_student, create_csv_student, create_student_blacklist, create_ex_student, create_TchrSkulKlassSubj, create_kb_entity, create_kb_artribute, create_kb_relationship, create_kb_facts, create_kb_rules, create_kb_instance, create_kb_taxonomies, create_knoledge_base, notifications, school_advert_info, student_analises, student_subject_rank, fee_structure, history_commands]
        self.conn = sql.connect(self.resourse_path(self.db_target_path))
        cursor = self.conn.cursor()
        for q in querry_list:
            cursor.execute(q)
            self.conn.commit()
        self.conn.close()

    def set_config(self):
        default_values = [
            "('current_action_class', '')",
            "('current_school_let', '')",
            "('current_term', 'First term')",
            "('current_font_size', 'medium')",
            "('current_font_size_value', '18')",
            "('font_size', '18sp')",
            "('authenticated_user_id', '')",
            "('sound_volume', '0.5')",
            "('admin_username', '')",
            "('admin_username2', '')",
            "('admin_email', '')",
            "('admin_stautus', '')",
            "('user_cat', '')",
            "('admin_userfunction', '')",
            "('admin_user_pwd', '')",
            "('is_admin_connected', '0')",
            "('has_updated_server', '0')",
            "('admin_school_id', '')",
            "('admin_school_name', '')",
            "('admin_school_location', '')",
            "('admin_school_moto', '')",
            "('admin_user_conn_unique_id', '')",
            "('admin_user_ac', '')", #autheticated code (agreed between main system and SMadmin, not saved in server)
            "('admin_type', '')",
            "('admin_function_code', '')",
            "('admin_function', '')",
            "('admin_date_created', '')",
            "('is_developer', '0')",
            "('is_teacher', '0')",
            "('is_school_admin', '0')",
            "('is_school_burser', '0')",
            "('is_principal', '0')",
            "('has_accepted_terms', '0')",
            "('acc', '')",
            "('language', 'English')",
            "('ref', '')",
            "('connecting_admin_user_pending', '0')",
            "('studentcsvcount', '0')",
            "('remote_access_level', '')",
            "('remote_access_enabled', '0')",
            "('school_logo', './assets/logo.png')",
            "('profile_pic', './assets/profile_pic.jpg')",
            "('apik', '')",

        ]

        self.conn = sql.connect(self.resourse_path(self.db_target_path))
        cursor = self.conn.cursor()
        for v in default_values:
            insert_to_config = f"""INSERT INTO config (c_name, c_value) VALUES {v};""" 
            try:
                cursor.execute(insert_to_config)
                self.conn.commit()
            except Exception:
                pass
        self.conn.close()

    def login_validation2(self, *ags):
        self.pwd = self._password.text

        if self._user_id.text == '':
            numb = self.num
        else:
           numb = (self._user_id.text).strip()
        
        if self._user_id.text != '' and self._password.text != '':  #

            flag = True

            if numb[0] == '+':

                self.number = numb #self.numb[1:]
                try:
                    for var in numb[1:]:
                        int(var)      
                except Exception:
                    flag = False
            else:
                self.number =((self.countrycode)+numb)
                try:
                    for var in numb:
                        int(var)
                    
                except Exception:
                    flag = False
            self.number = "+237699934706" #remove this
            passwd = "thony98" #remove this
            if flag:
                if self.db.get_config_value('authenticated_user_id') == '':
                    self.login()
                else:
                    if self.db.get_config_value('acc') == "":
                        self.login()
                    elif (self.db.get_config_value('authenticated_user_id') == (self.number).strip()) and (self.db.get_config_value('admin_user_pwd') == (passwd).strip()): #self._password.text
                        self.manager.current = "home_screen"
                    else:
                        self.gen_dialog_view(self.wrong_credential_eer_mssg)
            else:
                self.gen_dialog_view(self.value_err_txt)
                flag = True
        else:
            self.gen_dialog_view(self.all_field_err_txt)

    
    def login(self):
        params = urllib.parse.urlencode({'tel': self.number, 'password': self.pwd, })
        headers = {
            'Content-type': 'application/x-www-form-urlencoded',
            #'Authorization': 'Api-Key {key}'.format(key=str(self.apikey2)),
            #'x-api-key': f'{self.apikey2}',
            }
        log_in_url = 'http://127.0.0.1:8000//Accounts/api/token/'
        UrlRequest(
            log_in_url, 
            timeout=60,
            on_success = self.log_in_successful,
            on_error = self.connection_error,
            req_body = params,
            req_headers = headers,
            on_failure = self.log_in_failure,
            on_progress = self.log_in_progress,
    
        )
        
    def log_in_progress(self, result, *args):
        
        if self.language == 'Français':
            self.progress_message2= "Traitement de votre demande..."
        else:
            self.progress_message2= 'Processing your request...'

    def log_in_successful(self, result, *args):
        self.conf_code2 = ''
        if self.language == 'Français':
            self.progress_message2 = "succès"
        else:
            self.progress_message2 = 'logged in successfully'

        dta = (list(args))[0]
        refresh_tok = dta['refresh']
        access_tok = dta['access']

        self.db.set_config('ref', str(refresh_tok))
        self.db.set_config('acc', str(access_tok))

        details_url = 'http://127.0.0.1:8000//Accounts/member/{number}/'.format(number=(self.number))

        if self.db.get_config_value("authenticated_user_id") == '':
            header = {
                    'Content-type': 'application/x-www-form-urlencoded',
                    'Authorization': 'Bearer {token}'.format(token=str(access_tok)),
                    'x-api-key': f'{self.apikey2}',
                }
            
            UrlRequest(
                details_url, 
                timeout=120,
                on_progress = self.get_details_progressx,
                on_success = self.get_user_info,
                on_error = self.get_details_error,
                req_headers = header,
                on_failure = self.get_details_failure,
            )
        else:
            self.manager.current = "home_screen"

        self._user_id.text = ''
        self._password.text = ''

    def is_valid_email(self, email):
        pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        return re.match(pattern, email) is not None
    def get_user_info(self, result, *args):
        flag = True
        sckl_id = []
        school_id = ''
        try:
            dta = (list(args))[0]
            self.user_num = dta['tel']
            self.user_name = dta['user_name']
            self.user_name2 = dta['last_name']
            self.email = dta['email']
            self.country = dta['country']
            self.region = dta['region']
            self.acct_status  = dta['status']
            self.acct_user_cat = dta['user_cat']

            sckl_id = self.acct_status.split('_')

            if self.is_valid_email(sckl_id[1]):
                school_id = sckl_id[1]
            else:
                school_id = ''

        except Exception:
            flag = False


        self.db.set_config('authenticated_user_id', self.user_num)
        self.db.set_config('admin_username', self.user_name)
        self.db.set_config('admin_username2', self.user_name2)
        self.db.set_config('admin_email', self.email)
        self.db.set_config('admin_stautus', self.acct_status)
        self.db.set_config('admin_user_pwd', self.pwd)
        self.db.set_config('user_cat', self.acct_user_cat)
        self.db.set_config('admin_school_id', school_id)
    
        if str(self.acct_user_cat).lower()== 'teachers':
            self.db.set_config('is_teacher', '1')
        elif str(self.acct_user_cat).lower() == 'developer':
            self.db.set_config('is_developer', '1')
        elif str(self.acct_user_cat).lower() == 'school_admin':
            self.db.set_config('is_school_admin', '1')
        elif str(self.acct_user_cat).lower() == 'school_burser':
            self.db.set_config('is_school_burser', '1')
        
        if 'principal' in str(self.acct_status).lower():
            self.db.set_config('is_principal', '1')

        if 'burser' in str(self.acct_status).lower():
            self.db.set_config('is_school_burser', '1')

 
        if self.acct_user_cat != 'parents' and self.acct_user_cat != 'teacher':
            self.manager.current = 'home_screen'
        else:
            self.gen_dialog_view(self.not_admin_error)
        
        self.get_vals()
    
    def log_in_failure(self, result, *args):
        if self.language == 'Français':
            self.progress_message2= 'Échoué'
            loginfailtxt = "Échec de la connexion"
        else:
            self.progress_message2= 'Failed'
            loginfailtxt = 'Failed to login!'
        self.conf_code2 = ''
            
        self.gen_dialog_view(loginfailtxt)

    def connection_error(self, result, *args):
        if self.language == 'Français':
            self.progress_message2 = "Erreur de connexion"
        else:
            self.progress_message2 = 'connection error'
        self.conf_code2 = ''
        self.gen_dialog_view(self.connection_err_msg)

        #########
    def get_details_progressx(self, result, *args):
        if self.language == 'Français':
            self.progress_message2 = "Attendez..."
        else:
            self.progress_message2 = 'wait..'

    def get_details_error(self, result, *args):
        if self.language == 'Français':
            self.progress_message2 = "Une erreur inconnue s'est produite"
        else:
            self.progress_message2 = 'Error occured trying to get user profile data'

    def get_details_failure(self, result, *args):
        if self.language == 'Français':
            self.progress_message2 = "Attendez..."
        else:
            self.progress_message2 = 'Get user profile information failure'
        
    def gen_dialog_view(self, msssge):
        self.succesdialog = None
        if self.succesdialog is None:
            self.succesdialog = MDDialog(
                text = msssge,
                radius=[20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'Ok',
                        theme_text_color = 'Custom',
                        on_release = self.closesuccdialog,
                        ),

             
                    ],
              
                )
            self.succesdialog.open()

    def closesuccdialog(self, obj):
        if self.succesdialog is not None:
            self.succesdialog.dismiss()

    

    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)

    #Builder.load_file(resourse_path('assets/initial_desktop.kv'))

    

    Builder.load_string(login_screen)



class NotesList(TwoLineListItem):
    id = StringProperty("")
    _text = StringProperty("")
    s_text = StringProperty("")


class SchoolMenuHeader(MDBoxLayout):
    '''An instance of the class that will be added to the menu header'''
    school_menu_header = StringProperty('')
    language = StringProperty('')
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.app = App.get_running_app()
        self.language = self.app.config.get('store', 'lamguage')
        if self.language == 'Français':
            self.school_menu_header =  'Format de la note'
        else:
            self.school_menu_header = "Note's Format"

class Item(MDTextField):
    divider = None
    hint_text = StringProperty("")
    manager = ObjectProperty(None)

class ThreeAvatarClassList(ThreeLineAvatarListItem): #And other views using ThreeLineIconListItem
    msid = StringProperty("")
    _text = StringProperty("")
    s_text = StringProperty("")
    t_text = StringProperty("")
    mssgs_body = StringProperty("")
    image_source = StringProperty("")
    manager = ObjectProperty()

class NotificationClassList(ThreeLineAvatarListItem): #And other views using ThreeLineIconListItem
    id = StringProperty("")
    user = StringProperty('')
    school = StringProperty('')
    title = StringProperty('')
    body = StringProperty('')
    audience = StringProperty('')
    status = StringProperty('')
    date = StringProperty('')
    photo = StringProperty('')
    text = StringProperty('')
    s_text = StringProperty('')
    t_text = StringProperty('')
    ntype = StringProperty('')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.db = MysqlDatabase()

        self.apikey2 = self.db.get_config_value("apik")
        self.acc_token = self.db.get_config_value("acc")
        self.headers = {
                'Content-type': 'application/x-www-form-urlencoded',
                'Authorization': 'Bearer {token}'.format(token=str(self.acc_token)),
                'x-api-key': f'{self.apikey2}',
                }
    def details(self, obj):
        
        msg = f"id: {obj.id}, By: {obj.user}({obj.school}), Audience: {obj.audience}, Status: {obj.status}, date: {obj.date} \n\n [b]{obj.title}[/b]\n{obj.body}"

        decl_msg = "Close"
        accept_msg = "Delete"
        self.two_buttons_general_dailog(accept_msg, decl_msg, msg, self.inidelete_not_view)

    def inidelete_not_view(self, *args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass
        msg = "Do you want to delete this notification?"
        decl_msg = "Close"
        acc_msg = "Delete"

        self.two_buttons_general_dailog(acc_msg, decl_msg, msg, self.delete_notification)

    def delete_notification(self, *args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass
        UrlRequest(
            f'http://127.0.0.1:8000/api/deletenotification/{self.id}/', 
            on_success = self.notification_deleted,
            req_headers = self.headers,
            on_error = self.noti_delete_error,
            on_failure = self.noti_delete_fail,
            timeout=120,
            method = 'DELETE',
        )

    def notification_deleted(self, r, *args):
        self.db.delete_rows("notifications", "notifi_id", str(self.id))
        self.sussess_dialog("Deleted")

    def noti_delete_error(self, r, *args):
        self.sussess_dialog("Something went wrong! Please check your connections")

    def noti_delete_fail(self, r, *args):
        self.sussess_dialog("Failed")

    def two_buttons_general_dailog(self, accept_mssge, decline_mssg, label_text_mssg, callback):
   
        self.twobuttn_dialog = None
        if self.twobuttn_dialog is None:
            self.twobuttn_dialog = MDDialog(
                text = label_text_mssg,
                radius = [20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = decline_mssg,
                        theme_text_color='Custom',
                       on_release = self.closetwobuttndialog,
                    ),

                    MDFlatButton(
                        text = accept_mssge,
                        theme_text_color='Custom',
                        on_release = callback,
                    ),
                ]
            )
            self.twobuttn_dialog.open()

    def closetwobuttndialog(self,*args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass

    def sussess_dialog(self, msssge):
        self.succesdialog = None
        if self.succesdialog is None:
            self.succesdialog = MDDialog(
                text = msssge,
                radius=[20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'Ok',
                        theme_text_color = 'Custom',
                        on_release = self.closesuccdialog,
                        )
             
                    ],
              
                )
            self.succesdialog.open()


    def closesuccdialog(self, obj):
        if self.succesdialog is not None:
            self.succesdialog.dismiss()

class OneLineListClassList(OneLineListItem):
    _text = StringProperty("")

class MenuHeader(MDBoxLayout):
    '''An instance of the class that will be added to the menu header'''
    no_tblecolmn_header = StringProperty('')
    language = StringProperty('')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.no_tblecolmn_header = "Menu"





class WriteNotes(MDCard):
    tltl_hnt_t = StringProperty('')
    tchar_font_size = StringProperty('18sp')
    bdy_nte_hnt_t = StringProperty('')
    bchar_font_size = StringProperty('16sp')
    note_photo_btn_txt = StringProperty('')
    send_as_advertbtn_txt = StringProperty('')
    remote_access_error_messg = StringProperty('')
    language = StringProperty('')
    remote_access_level_error_messg = StringProperty('')
    all_fields_required_err = StringProperty('')
    connection_err_mssge = StringProperty('')
    connection_fail_mssge = StringProperty('')
    school_profile_pic =StringProperty('')
    image_file = StringProperty('')
    sent_success_d_text = StringProperty('')
    filed_close__ = StringProperty('')
    current_user_id = StringProperty('')
    field_failed__ = StringProperty('')
    field_converted_successflly__ =StringProperty('')
    field_delete__ = StringProperty('')
    list_ntes_btn_txt = StringProperty('')
   
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.db = MysqlDatabase()
        self.success_sound = SoundLoader.load(self.resourse_path("assets/notessavebtn.wav"))
        self.failure_sound = SoundLoader.load(self.resourse_path("assets/errorbtn1.wav"))
        self.req_sound = SoundLoader.load(self.resourse_path("assets/req_sound.wav"))

        if self.language == 'Français': ##text == 'Oui'
            self.convertto_text = ["Convertir en fichier PDF", "Convertir en fichier texte", "Créer des données CSV ou de table"]
            self.note_fmt_text = ['texte brut', 'table']
            self.font_size_list = ["minuscule", "petite", "Douleur moyenne", "grande", "grandes"]
        else:
            self.convertto_text = ['Convert to PDF file','Convert to Text file', 'Create CSV or Table data']
            self.note_fmt_text = ['plain text', 'table']
            
            self.font_size_list = ['tiny', 'small', 'medium', 'big', 'large']
         ##
        self.get_vals()
        self.create_obj()
        self.notesview()

    def on_leave(self, *args):
        pass
        #self.update_notes_db()

    def create_obj(self):
        self.manager_open = False
      
        self.root_path = os.path.expanduser("~")

    
       
        self.imagefilemanager = MDFileManager(
            exit_manager = self.imageexit_file_manager,
            select_path=self.imageselect_path,
            ext = [".jpg", ".png"],
            icon_selection_button="pencil",
            icon_color="brown",
            background_color_toolbar="brown"
        )

        ################
        self.notesType = "plain" #remove this from here and set it from drop down menu
        
        convert_to = [
            {"viewclass": "OneLineListItem",
             "text": f"{conv}",
             "height": dp(60),
             "on_release": lambda x=conv: self.converta_notes_callback(x, "plain"),
             } for conv in self.convertto_text
        ]
        self.conver_notes_obj = MDDropdownMenu(

            items=convert_to,
            width_mult=2
        )
        ######################
        ########################
        note_fmt = [
            {"viewclass": "OneLineListItem",
             "text": f"{fmt}",
             "height": dp(60),
             "on_release": lambda x=fmt: self.note_formt_menu_callback(x),
             } for fmt in self.note_fmt_text
        ]

        self.note_fmt_menu_obj = MDDropdownMenu(
            #background_color=self.theme_cls.primary_light,
            items=note_fmt,
            width_mult=2
        )

        ###############
        font_sizes = [
            {"viewclass": "OneLineListItem",
             "text": f"{size}",
             "height": dp(60),
             "on_release": lambda x=size: self.font_size_menu_callback(x),
             } for size in self.font_size_list
        ]
        self.font_size_menu = MDDropdownMenu(

            items=font_sizes,
            width_mult=4
        )

        ########################
       
       
        self.gen_font_size = self.db.get_config_value('font_size')
        self.current_volume_slider_value = self.db.get_config_value('sound_volume')
        self.volume_slider_value = math.ceil(float(self.db.get_config_value('sound_volume')) * 100)
       
    def notesview(self):
        self.get_vals()
        self.nStore = self.db.querry_data_all('note', '*')
        note_keys = []
        for n in self.nStore:
            note_keys.append(n[0])
       
        notes = [
            {"viewclass": "OneLineListItem",
             "text": f"{note}",
             "height": dp(50),
             "on_release": lambda x=note: self.note_menu_callback(x),
             } for note in note_keys
        ]

        self.notes_menu = MDDropdownMenu(
           
            items=notes,
            width_mult=2
        )

    def list_notes_callbackk(self, button):
        self.notes_menu.caller = button
        self.notes_menu.open()
        
    def note_menu_callback(self, text_item):
        self.current_action_id = text_item
        if self.language == 'Français':
            tx1 = 'Notes enregistrées'
        else:
            tx1 = "Notes Saved"
        if self._ntitle_id.text != "" and self._nbode_id.text !="":
            try:
                self.add_notes("plain")
            except Exception:
                pass
            toast(tx1)
        self.notes_menu.dismiss()
        titl =  text_item
        #try:
        bd = str((self.db.query_single_row('note', '*', f"ntitle = '{text_item}'"))[1])
        #except Exception:
        #    pass
        self.open_notes_for_edit(titl, bd)
 
    def open_notes_for_edit(self, ttle, body):
        self._ntitle_id.text = ttle
        self._nbode_id.text = body

        if self.language == 'Français':
            tx1 = 'Notes prêtes à être mises à jour'
        else:
            tx1 = 'Notes ready to be updated'

    def update_notes_db(self, *args):
        if self.language == 'Français':
            n_updated_text = ''
            err_text = 'Something went wrong while updating notes'
        else:
            n_updated_text = 'Notes updated'
            err_text = 'Something went wrong while updating notes'
        if (len(self._ntitle_id.text) <= 100):
            if (self._ntitle_id.text).strip() != '':
                try:
                    notes_exists = len(self.db.query_single_row('note','ntitle', (self._ntitle_id.text).strip())) > 0
                except Exception:
                    notes_exists = False
                try:
                    if notes_exists:
                        self.db.update_row('note', 'nbody', self._nbode_id.text, 'ntitle', (self._ntitle_id.text).strip())
                        self._ntitle_id.text = ''
                        self._nbode_id.text = ''
                        toast(n_updated_text)
                    else:
                        self.add_notes()
                except Exception:
                    toast(err_text)


    def get_vals(self):
        self.objDatetimenow = datetime.now()
        self.strDatetime = f"{self.objDatetimenow.day}/{self.objDatetimenow.month}/{self.objDatetimenow.year}   {self.objDatetimenow.hour}:{self.objDatetimenow.minute}"
       
        self.school_email = self.db.get_config_value("admin_school_id")
        self.access_tok = self.db.get_config_value('acc')
        self.remote_access_level = self.db.get_config_value("remote_access_level")
        self.remote_access_enabled = int(self.db.get_config_value("remote_access_enabled"))
        self.school_profile_pic = self.db.get_config_value('profile_pic')
        self.admin_connected = int(self.db.get_config_value('is_admin_connected'))
        self.apikey2 = self.db.get_config_value('apik')
        self.current_user_id = self.db.get_config_value('authenticated_user_id')

        try:
            self.notes = self.db.query_single_row("note", '*', f"ntitle = {self.cid}")
            self.bdy_nte_hnt_t = str(self.notes[1])
        except Exception:
            pass
        if self.language == 'Français':
            self.remote_access_error_messg = "Désolé ! Vous n'avez pas activé votre école pour l'accès à distance. Pour ce faire, allez dans les paramètres !"
            self.remote_access_level_error_messg = "Désolé ! Votre système fonctionne au niveau 1, ce qui ne vous permet pas d'envoyer des notifications."
            self.all_fields_required_err = "Tous les entrées sont obligatoires"
            self.connection_err_mssge = 'Erreur ! Veuillez vérifier votre connexion Internet.'
            self.connection_fail_mssge = "Non réussi"
            self.sent_success_d_text = 'Envoyé'
            self.filed_close__ = 'FERMER'
            self.field_failed__ = 'Raté'
            self.field_converted_successflly__ = "Conversion réussie"
            self.field_delete__ = 'Supprimer'
            self.tltl_hnt_t = "Titre de la note"
            self.bdy_nte_hnt_t = "Tapez des notes"
            self.note_photo_btn_txt = 'Photo'
            self.send_as_advertbtn_txt = 'send as school advert.. info..'
            self.sent_success_d_text = 'Envoyé'
            self.list_ntes_btn_txt = "Notes"
       
        else:
            self.remote_access_error_messg = 'Sorry! You have not enabled your school for remote access. To do this, go to Settings!'
            self.remote_access_level_error_messg = 'Sorry! Your System operate at (level 1) which does not permit you to sent Notifications'
            self.all_fields_required_err = "All fields are required"
            self.connection_err_mssge = 'Error! Please check your Internet connection'
            self.connection_fail_mssge = "Failed"
            self.sent_success_d_text = 'Sent'
            self.filed_close__ = 'CLOSE'
            self.field_failed__ = 'Failed'
            self.field_converted_successflly__ = "Converted Successfully"
            self.field_delete__ = 'Delete'
            self.tltl_hnt_t = "Note`s title"
            self.bdy_nte_hnt_t = "Type notes"
            self.note_photo_btn_txt = 'Photo'
            self.send_as_advertbtn_txt = 'send as school advert.. info..'
            self.sent_success_d_text = 'Sent'
            self.list_ntes_btn_txt = "List Notes"
    
    
        self.school_profile_pic = self.db.get_config_value('profile_pic')


    def open_advert_photo_filemager(self, *args):
        self.imagefilemanager.show(self.root_path)
       
        self.manager_open = True

    def imageexit_file_manager(self, *args):
        self.imagefilemanager.close()

    def font_size_callback(self, button):
        self.font_size_menu.caller = button
        self.font_size_menu.open()

    def imageselect_path(self, path:str):
       
        self.imagefilelable =  os.path.basename(path)
        self.image_file = path
        self.image_filename =  os.path.basename(path)

        self.note_photo_btn_txt = self.image_filename
        self.exit_imagefile_manager()

    def exit_imagefile_manager(self, *args):
        self.manager_open = False
        self.imagefilemanager.close()

        
    def font_size_menu_callback(self, text_item):
        try:
            self.font_size_menu.dismiss()
        except Exception:
            pass
        if text_item == "tiny" or text_item == "minuscule":
            self.tchar_font_size = "9sp"
            self.bchar_font_size = "7sp"
        if text_item == "small" or text_item == "petite":
            self.tchar_font_size = "14sp"
            self.bchar_font_size = "11sp"
        elif text_item == "medium" or text_item == "Douleur moyenne":
            self.tchar_font_size = "23sp"
            self.bchar_font_size = "18sp"
        elif text_item == "big" or text_item == "grande":
            self.tchar_font_size = "28sp"
            self.bchar_font_size = "23sp"
        elif text_item == "large" or text_item == "grandes":
            self.tchar_font_size = "35sp"
            self.bchar_font_size = "30sp"
        self.db.set_config('current_font_size', text_item)
        self.db.set_config('current_font_size_value', self.bchar_font_size)

    def change_note_type(self, button):
        self.note_fmt_menu_obj.caller = button
        self.note_fmt_menu_obj.open()

    def note_formt_menu_callback(self, text):
        self.ntype = text


    def inidelete_note(self, *args):
        if self.language == 'Français':
            delete_massage = "Êtes-vous sûre de vouloir supprimer la note ?"
          
        else:
            delete_massage = "Are you sure you want to delete note?"
          
        self.deletentegedailog = None
        if self.deletentegedailog is None:
            self.deletentegedailog = MDDialog(
                text = delete_massage,
                radius=[20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'OK',
                        theme_text_color='Custom',
                        on_release = self.closedeletdialog,
                        ),
                    MDFlatButton(
                        text = self.field_delete__,
                        theme_text_color='Custom',
                        on_release = self.delete_note,
                        )
                    ],
                )
            self.deletentegedailog.open()
            self.play_requ_sonud()

    def closedeletdialog(self, obj):
        if self.deletentegedailog is not None:
            self.deletentegedailog.dismiss()

    def delete_note(self, *args):
        try:
            self.deletentegedailog.dismiss()
        except Exception:
            pass 
        if self._ntitle_id.text != "":

            try:
                self.db.delete_rows('note', 'ntitle', (self._ntitle_id.text).strip())
                self.play_succ_sound()
                self.sussess_dialog(self.field_delete__) 

            except Exception:
                self.play_fail_sound()
                self.sussess_dialog(self.field_failed__)
       
            self._ntitle_id.text = ''
            self._nbode_id.text = ''
        self.get_vals()

    def clean_nte_text_field(self):
        self._ntitle_id.text = ''
        self._nbode_id.text = ''
    
    def get_admin_user_name(self):
        try:
            return os.getlogin()
        except Exception:
            return None
        
    def convNotesToPdf(self, button):
        self.conver_notes_obj.caller = button
        self.conver_notes_obj.open()

    def converta_notes_callback(self, text_item, ctype):
        self.ctype = ctype
        if self.conver_notes_obj:
            self.conver_notes_obj.dismiss()
        flag = True
        if self.language == 'Français':
            self.convert_vall = "Conversion de votre fichier"
        else:
            self.convert_vall = "Converting your file"


        if self.get_admin_user_name() != None:
            self.ntedirectory = self.resourse_path(f"C:\\Users/{self.get_admin_user_name()}/Documents/SchoolMAN/Notes/")
        else:
            self.ntedirectory = self.resourse_path(f"{pathlib.Path.home() / 'Ducuments'}/SchoolMAN/Notes/")

        if not os.path.exists(self.ntedirectory):
            os.makedirs(self.ntedirectory)

        if (self._ntitle_id.text != "" and self._nbode_id.text != "") or len(self.csv_list) != 0:
            #try:   
         
            if text_item == 'Convert to Text file' or text_item == 'Convertir en fichier texte':
                self.ntefilename = str((self._ntitle_id.text)[:100])+'.txt'
                self.ntefile_path = os.path.join(self.ntedirectory, self.ntefilename)
            elif text_item == 'Convert to PDF file' or text_item == 'Convertir en fichier PDF':
                self.ntefilename = str((self._ntitle_id.text)[:100])+'.pdf'
                self.ntefile_path = os.path.join(self.ntedirectory, self.ntefilename)
            elif text_item == 'Create CSV or Table data' or text_item == 'Créer des données CSV ou de table':
                if ctype == "table":
                    pass #self.filename = str((self.table_def_box_wdget.ids._ttitle.text)[:25])+'.csv'
                elif ctype == "plain" or ctype == "texte brut":
                    self.ntefilename = str((self._ntitle_id.text)[:100])+'.csv'
                else:
                    pass
                self.ntefile_path = os.path.join(self.ntedirectory, self.ntefilename)
            #except Exception:
            #    self.play_fail_sound()
                #self.convert_failure()
            #    self.sussess_dialog("failed")
            #    flag = False
            if flag:
                if text_item == 'Convert to Text file' or text_item == 'Convertir en fichier texte':
                    #self._thread = threading.Thread(target=self._convert_notes_to_TEXT)
                    #self._thread.start()
                    self._convert_notes_to_TEXT()
                elif text_item == 'Convert to PDF file' or text_item == 'Convertir en fichier PDF':
                    #self._thread = threading.Thread(target=self._convert_notes_to_PDF)
                    #self._thread.start()
                    target=self._convert_notes_to_PDF()
                elif text_item == 'Create CSV or Table data' or text_item == 'Créer des données CSV ou de table':
                    #self._thread = threading.Thread(target=self.create_notes_csv)
                    #self._thread.start()
                    self.create_notes_csv()

        else:
            pass

    @mainthread
    def create_notes_csv(self, *args):
    
        try:
        
            with open(self.ntefile_path, 'w') as csvfile:
                csvwriter = csv.writer(csvfile)
                if self.ctype == "table":
                    if self.list_title_on_table != []:
                        csvwriter.writerow(self.list_title_on_table)
                        csvwriter.writerows(self.csv_list)
                    else:
                        csvwriter.writerows(self.csv_list)
                    #ttl = self.table_def_box_wdget.ids._ttitle.text
                else:# self.ctype == "plain": 
                    list1 = (self._nbode_id.text).splitlines()
                    header = list1[0]
                    del list1[0]
                    rows = []
                    for line in list1:
                        if len(line.split(",")) > 1:
                            '''if len(line.split(",")) != len(header):
                                flag = False
                                erl = line.split(",")
                                break'''
                            rows.append(line.split(","))
                        #else:
                        #    flag = False
                    csvwriter.writerow(header.split(","))
                    csvwriter.writerows(rows) 
                    #ttl = self._title.text
                #self.app.config.set('store', 'recent_created_table', ttl)
                #
                #self.add_notes("table")
                self.sussess_dialog(self.field_converted_successflly__)
                self.csv_list = []
                self.list_title_on_table = []
                self.row_id_txt = 0
                self.row_valuetxt = ""
        except Exception:
            self.sussess_dialog(self.field_failed__)
            #self.convert_failure("")
                
    def _convert_notes_to_PDF(self, *args):  #def rd(self, *args):
        flag =  True
        time = datetime.now()
        minute = time.minute
        hour = time.hour
        day = time.day
        month = time.month
        year = time.year
        self.datetxt = f"{minute}{hour}{day}{month}{year}"

        if flag:
            pdf = FPDF()
            pdf.add_page() 
            pdf.set_font("Arial", size = 25, style="B") 
            # create a cell 
            pdf.set_margins(10, 15, 20)
            pdf.cell(200, 10, txt = self._ntitle_id.text+"\n", ln = 1, align = 'C') #Note Title
            pdf.set_font("Arial", size = 12, style="I")
            pdf.cell(200, 10, txt = self.datetxt,ln = 2, align = 'C') #Date
            pdf.cell(200, 10, txt = " ", ln = 1, align = 'C') ##Emty line
            pdf.set_font("Arial", size = 20, style="")
            pdf.multi_cell(w=200, h=10, txt = self._nbode_id.text, align = 'J') #Body
           
            try:
                pdf.output(os.path.join(self.ntedirectory, self.ntefilename))
                
                self.sussess_dialog(self.field_converted_successflly__)
            except Exception:
                self.sussess_dialog(self.field_failed__)   
            
    
        """"indicate the user that is donwloading in the widget here"""   
    @mainthread
    def _convert_notes_to_TEXT(self, *args):
        try:
            with open(self.ntefile_path, 'w') as file:
                file.write(self._ntitle_id.text+"\n\n"+self._nbode_id.text)
                self.sussess_dialog(self.field_converted_successflly__)

        except Exception:
          
            self.sussess_dialog(self.field_failed__)
            #self.convert_failure()




    def add_notes(self, ntype="plain"):  
        if self.language == 'Français':
            if ntype == "advert":
                tx1 = "Votre annonce a été envoyée avec succès !"
                tx2 = f"{tx1}! mais il y avait une erreur en essayant de sauvegarder vos notes"
                tx3 = f"{tx1}! mais rien n'a été sauvegardé ! Vos notes doivent avoir un titre."
            else:
                tx1 = 'Notes sauvegardées'
                tx2 = 'Une erreur s’est produite lors de la tentative d’enregistrement de vos notes'
                tx3 = 'Rien n’a été sauvé'
        else:
            if ntype == "advert":
                tx1 = "Your Advertisement was sent successfully"
                tx2 = f"{tx1}! but There was an error trying to save your notes"
                tx3 = f"{tx1}! but Nothing was saved! Your Notes Must have a Title"
           
            else:
                tx1 = 'Notes Saved'
                tx2 = 'There was an error trying to save your notes'
                tx3 = 'Nothing was saved! Your Notes Must have a Title'

        if self._ntitle_id.text != '' and self._nbode_id.text != '':
            if self.image_file != '':
                img = self.image_file
            else:
                img = None
            try:
                fields = "ntitle, nbody, nuser, ntype, created_on, otherinfo, image"
                values_str = f"'{(self._ntitle_id.text)[:100]}', '{self._nbode_id.text}', '{self.current_user_id}', '{self.notesType}', '{self.strDatetime}', '{None}', '{img}'"
                
                self.db.insert_into_table('note', fields, values_str)
                self.sussess_dialog(tx1)
                self.play_succ_sound()
                self._ntitle_id.text = ''
                self._nbode_id.text = ''
            
            except Exception:
                self.play_fail_sound()
                self.sussess_dialog(tx2)
        else:
            self.play_fail_sound()
            self.sussess_dialog(tx3)

      
    def open_table_filemager(self, *args):

        self.manager_open = True
    
    def inisend_advert(self, *args):
        if self.language == 'Français':
            text = "Voulez-vous utiliser publiquement le texte comme information publicitaire pour votre école ?"
        else:
            text = "Do you want to publicly use the text as advertizing information for your school ?"
        self.two_buttons_general_dailog(self.sent_success_d_text, self.filed_close__, text, self.send_advert)
                 
    def send_advert(self, *args):
        if self.language == 'Français':
            self.admin_not_conn = "Désolé ! Vous n'êtes pas encore connecté à une école."
        else:
            self.admin_not_conn = "Sorry! You are not connected with any school yet"

        flag = True
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass
        file_exist = True
        if os.path.exists(self.image_file):
            img = self.image_file
        elif os.path.exists(self.school_profile_pic):
            img = self.school_profile_pic
        else:
            file_exist = False
        
        if self.admin_connected:
            if (self._ntitle_id.text).strip() != '' and (self._nbode_id.text).strip() != '':
                if file_exist:
                    params = MultipartEncoder(fields={'image': (img, open(img, 'rb'),), 'school_id': self.school_email, 'advert_title': self._ntitle_id.text, 'advert_body': self._nbode_id.text,})
                else:
                    params = MultipartEncoder(fields={'school_id': self.school_email, 'advert_title': self._ntitle_id.text, 'advert_body': self._nbode_id.text,})       
                headers = {
                    'Content-type': params.content_type,
                    'Authorization': 'Bearer {token}'.format(token=str(self.access_tok)),
                    'x-api-key': f'{self.apikey2}',
                    }
                try:
                    response = requests.post(
                        'http://127.0.0.1:8000/api/skuladvertlist/',
                        data=params, 
                        headers=headers,
                        timeout=180,
                    )
                except Exception:
                    flag = False
                
                try:
                    if flag:
                        if response.status_code < 220:
                            self.upload_advert_success(response, response.json())
                        else:
                            self.connection_failure_view(response, response.json())
                    else:
                        self.error_connection_view(response, response.json())
                except Exception:
                    pass
            else:
                self.sussess_dialog(self.all_fields_required_err)

        else:
            self.sussess_dialog(self.admin_not_conn)
       
    def error_connection_view(self, r, *args):
        self.sussess_dialog(self.connection_err_mssge)

    def connection_failure_view(self, r, *args):
        self.sussess_dialog(self.connection_fail_mssge)

    def upload_advert_success(self, r, data):
        self.add_notes('advert')

    def two_buttons_general_dailog(self, accept_mssge, decline_mssg, label_text_mssg, callback):
   
        self.twobuttn_dialog = None
        if self.twobuttn_dialog is None:
            self.twobuttn_dialog = MDDialog(
                text = label_text_mssg,
                radius = [20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = decline_mssg,
                        theme_text_color='Custom',
                       on_release = self.closetwobuttndialog,
                    ),

                    MDFlatButton(
                        text = accept_mssge,
                        theme_text_color='Custom',
                        on_release = callback,
                    ),
                ]
            )
            self.twobuttn_dialog.open()

    def closetwobuttndialog(self,*args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass

    def sussess_dialog(self, msssge):
        self.succesdialog = None
        if self.succesdialog is None:
            self.succesdialog = MDDialog(
                text = msssge,
                radius=[20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'Ok',
                        theme_text_color = 'Custom',
                        on_release = self.closesuccdialog,
                        )
             
                    ],
              
                )
            self.succesdialog.open()


    def closesuccdialog(self, obj):
        if self.succesdialog is not None:
            self.succesdialog.dismiss()

    def play_requ_sonud(self):

        if self.req_sound:
            self.req_sound.volume = self.current_volume_slider_value
            self.req_sound.play()
        #except Exception:
        #    pass

    def play_succ_sound(self):
        #try:
        if self.success_sound:
            self.success_sound.volume = self.current_volume_slider_value
            self.success_sound.play()
        #except Exception:
        #    pass

    def play_fail_sound(self):
        if self.failure_sound:
            #try:
            self.failure_sound.volume = self.current_volume_slider_value
            self.failure_sound.play()
            #except Exception:

    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)

  
class WriteNotification(MDCard):
    cid = StringProperty('')
    write_notifi_lbl_txt = StringProperty('')
    field_title_lbl_txt = StringProperty('')
    tchar_font_size = StringProperty('18sp')
    value_type_body_lbl_txt = StringProperty('')
    bchar_font_size = StringProperty('16sp')
    choose_notifi_audience_btn_text = StringProperty('')
    choose_notifi_status = StringProperty('')
    progressing_lbl_txt = StringProperty('')
    language = StringProperty('')
    max_xter_error_mssg = StringProperty('')
    all_fields_required_err = StringProperty('')
    remote_access_level_error_messg = StringProperty('')
    remote_access_error_messg = StringProperty('')
    fail_web_access = StringProperty('')
    unknwn_err = StringProperty('')
    sent_success_d_text = StringProperty('')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.db = MysqlDatabase()
        self.success_sound = SoundLoader.load(self.resourse_path("assets/notessavebtn.wav"))
        self.failure_sound = SoundLoader.load(self.resourse_path("assets/errorbtn1.wav"))
        self.req_sound = SoundLoader.load(self.resourse_path("assets/req_sound.wav"))

        self.gen_font_size = self.db.get_config_value('font_size')
        self.current_volume_slider_value = self.db.get_config_value('sound_volume')
        self.volume_slider_value = math.ceil(float(self.db.get_config_value('sound_volume')) * 100)
       
        if self.language == 'Français': ##text == 'Oui'
            self.convertto_text = ["Convertir en fichier PDF", "Convertir en fichier texte", "Créer des données CSV ou de table"]
            self.audience_list = ['Enseignants', 'Parents', 'Ingénieurs SchoolMan']
            self.notifi_status_list = ['Aucune', 'urgente', 'Rappel', 'Note sérieuse', 'Avertissement']
            self.font_size_list = ["minuscule", "petite", "Douleur moyenne", "grande", "grandes"]
        else:
            self.convertto_text = ['Convert to PDF file','Convert to Text file', 'Create CSV or Table data']
            self.audience_list = ['teachers', 'parents', 'parents owing fees', 'developers']
            self.notifi_status_list = ['None', 'Urgent', 'Reminder', 'Seriouse Note', 'Warning']
            
            self.font_size_list = ['tiny', 'small', 'medium', 'big', 'large']

        self.get_vals()
        self.create_objects()
    def create_objects(self):
         ################
        ######################
        
        choose_audient_view_class = [
            {"viewclass": "OneLineListItem",
             "text": f"{aud}",
             "height": dp(60),
             "on_release": lambda x=aud: self.noti_audience_callback(x),
             } for aud in self.audience_list
        ]
        self.noti_audience_view = MDDropdownMenu(

            items=choose_audient_view_class,
            width_mult=2
        )
        ######
        choose_noti_status_view_class = [
            {"viewclass": "OneLineListItem",
             "text": f"{status}",
             "height": dp(60),
             "on_release": lambda x=status: self.noti_status_callback(x),
             } for status in self.notifi_status_list
        ]

        self.notifi_status_drpdwn_view = MDDropdownMenu(

            items=choose_noti_status_view_class,
            width_mult=2
        )

        ###############

    def get_vals(self):
        self.superuser_id = self.db.get_config_value("authenticated_user_id")
        self.school_email = self.db.get_config_value("admin_school_id")
        self.apikey2 = self.db.get_config_value('apik')
        self.access_tok = self.db.get_config_value('acc')
        self.admin_connected = int(self.db.get_config_value('is_admin_connected'))
        self.remote_access_level = self.db.get_config_value("remote_access_level")
        self.remote_access_enabled = int(self.db.get_config_value("remote_access_enabled"))
       
        if self.language == 'Français':
            self.max_xter_error_mssg = 'Veuillez vérifier le nombre maximum de caractères requis'
            self.all_fields_required_err = "Tous les entrées sont obligatoires"
            self.remote_access_level_error_messg = "Désolé ! Votre système fonctionne au niveau 1, ce qui ne vous permet pas d'envoyer des notifications."
            self.remote_access_error_messg = "Désolé ! Vous n'avez pas activé votre école pour l'accès à distance. Pour ce faire, allez dans les paramètres !"
            self.fail_web_access = "Échec ! Veuillez vérifier si vous avez des connexions."
            self.unknwn_err = "Une erreur inconnue s’est produite"
            self.sent_success_d_text = 'Envoyé'
            self.write_notifi_lbl_txt = 'Écrire une notification'
            self.field_title_lbl_txt = 'Title'
            self.value_type_body_lbl_txt = 'Type'
            self.choose_notifi_audience_btn_text = 'Choisir le public'
            self.choose_notifi_status = 'Choisir le statut'

        else:
            self.max_xter_error_mssg = 'Please check the Maximum number of characters required'
            self.all_fields_required_err = "All fields are required"
            self.remote_access_level_error_messg = 'Sorry! Your System operate at (level 1) which does not permit you to sent Notifications'
            self.remote_access_error_messg = 'Sorry! You have not enabled your school for remote access. To do this, go to Settings!'
            self.fail_web_access = 'Failed! Please check if you have connections'
            self.unknwn_err = "Unknown error occured"
            self.sent_success_d_text = 'Sent'
            self.write_notifi_lbl_txt = 'Write notification'
            self.field_title_lbl_txt = 'Title'
            self.value_type_body_lbl_txt = 'Body'
            self.choose_notifi_audience_btn_text = 'Choose Audience'
            self.choose_notifi_status = 'Choose Status'


    def choose_notification_audient_view(self, button):
        self.noti_audience_view.caller = button
        self.noti_audience_view.open()

    def choose_notification_status_view(self, button):
        self.notifi_status_drpdwn_view.caller = button
        self.notifi_status_drpdwn_view.open()

    def noti_status_callback(self, text):
        self.choose_notifi_status = text
        self.notifi_status_drpdwn_view.dismiss()

    def noti_audience_callback(self, text):
        self.choose_notifi_audience_btn_text = text
        self.noti_audience_view.dismiss()
    
    def send_notification_view(self, *args):
        if self.language == 'Français':
            chse_audce_err = 'Veuillez choisir un public'
            chse_status_err = 'Veuillez choisir un statut'
            self.admin_not_conn = "Désolé ! Vous n'êtes pas encore connecté à une école."
        else:
            chse_audce_err = 'Please choose audience'
            chse_status_err = 'Please choose status'
            self.admin_not_conn = "Sorry! You are not connected with any school yet"

        if (self._notitficatn_titlt_id.text).strip() == '':
            title = self.choose_notifi_status
        else:
            title = self._notitficatn_titlt_id.text
       
        
        if self.admin_connected:
            if (self.choose_notifi_audience_btn_text != 'Choose Audience') and (self.choose_notifi_audience_btn_text != 'Choisir le public'):
                if (self.choose_notifi_status != 'Choose Status') and (self.choose_notifi_status != 'Choisir le statut'):
                    if (self._notitficatn_body_id.text).strip() != '':
                        if (len(self._notitficatn_body_id.text) <= 5000) and len(self._notitficatn_titlt_id.text) <= 100:
                            params = urllib.parse.urlencode({'user_id': self.superuser_id, 'school_id': self.school_email, 'notification_title': title, 'notification_body': self._notitficatn_body_id.text, 'audience': self.choose_notifi_audience_btn_text, 'status': self.choose_notifi_status, 'date': datetime.now()})
                            headers = {
                                'Content-type': 'application/x-www-form-urlencoded',
                                'Authorization': 'Bearer {token}'.format(token=str(self.access_tok)),
                                'x-api-key': f'{self.apikey2}',
                                }
                            log_in_url = 'http://127.0.0.1:8000/api/crteschoolnotificatn/'
                            UrlRequest(
                                log_in_url, 
                                timeout=60,
                                on_success = self.notifi_send_successful,
                                on_error = self.notifi_sent_error,
                                req_body = params,
                                req_headers = headers,
                                on_failure = self.notifi_sent_failure,
                                on_progress = self.sending_notifi,
                        
                            )
                        else:
                            self.sussess_dialog(self.max_xter_error_mssg)
                    else:
                        self.sussess_dialog(self.all_fields_required_err)
                else:
                    self.sussess_dialog(chse_status_err)
            else:
                self.sussess_dialog(chse_audce_err)
       
        else:
            self.sussess_dialog(self.admin_not_conn)

    def notifi_sent_error(self, result, *args):
        self.sussess_dialog(self.fail_web_access)

    def notifi_sent_failure(self, result, *args):
        self.sussess_dialog(self.unknwn_err)

    def sending_notifi(self, result, *args):
        self.progressing_lbl_txt = 'Sending notification'

    def notifi_send_successful(self, result, *args):
        self.progressing_lbl_txt = 'Sent'

        dta = (list(args))[0]
        
        notifi_fields = 'notifi_id, user_id, school_id, notification_title, notification_body, audience, status, sent, sent_date'
        values_str = f"'{dta['id']}', '{dta['user_id']}', '{dta['school_id']}', '{dta['notification_title']}', '{dta['notification_body']}', '{dta['audience']}', '{dta['status']}', 1, '{dta['date']}'"

        try:
            self.db.insert_into_table('notifications', notifi_fields, values_str)
        except Exception:
            pass
        self._notitficatn_body_id.text = ''
        self._notitficatn_titlt_id.text = ''
        self.sussess_dialog(self.sent_success_d_text)
        self.get_vals()

    def play_requ_sonud(self):

        if self.req_sound:
            self.req_sound.volume = self.current_volume_slider_value
            self.req_sound.play()
        #except Exception:
        #    pass

    def play_succ_sound(self):
        #try:
        if self.success_sound:
            self.success_sound.volume = self.current_volume_slider_value
            self.success_sound.play()
        #except Exception:
        #    pass

    def play_fail_sound(self):
        if self.failure_sound:
            #try:
            self.failure_sound.volume = self.current_volume_slider_value
            self.failure_sound.play()
            #except Exception:


    def sussess_dialog(self, msssge):
        self.succesdialog = None
        if self.succesdialog is None:
            self.succesdialog = MDDialog(
                text = msssge,
                radius=[20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'Ok',
                        theme_text_color = 'Custom',
                        on_release = self.closesuccdialog,
                        )
             
                    ],
              
                )
            self.succesdialog.open()

    def closesuccdialog(self, obj):
        if self.succesdialog is not None:
            self.succesdialog.dismiss()

    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)
class Register_Student(MDCard):
    cschool = StringProperty('')
    ctable = StringProperty('')

    s_f_name_lbl = StringProperty("")
    s_l_name_lbl = StringProperty("")
    shealth_lbl = StringProperty("")
    ssex_lbl = StringProperty("")
    sdob_lbl = StringProperty("")
    place_ob_lbl = StringProperty("")
    sfathername_lbl = StringProperty("")
    sfatheroccupatn_lbl = StringProperty("")
    sfathercontact_lbl = StringProperty("")
    smothername_lbl = StringProperty("")
    smotheroccupatn_lbl = StringProperty("")
    smothercontact_lbl = StringProperty("")
    sresidence_lbl = StringProperty("")
    series_lbl = StringProperty("")
    gender = StringProperty("")
    varse_opt_fld_txt_lbl = StringProperty('')
    sistransfercase_lbl = StringProperty("")
    istransfercase = BooleanProperty(False)
    istransfer_case_btn_txt = StringProperty('')
    sreasonsons_fortransr_lbl = StringProperty("")
    seasonsons_fortransr_txt_box = StringProperty("")
    reasontranfrdisabled = BooleanProperty(True)
    sclass_lbl = StringProperty("")
    c_date = StringProperty("")
    stotal_registration_lbl = StringProperty("")
    adm_num_std_reg_frm = StringProperty('')
    sadm_number_lble = StringProperty("")
    regist_std_btn_txt = StringProperty('')
    sdob_txt_box = StringProperty('')
    ctable = StringProperty("")
    cschool = StringProperty("")
    select_kls_txt_err = StringProperty('')
    swlect_gender = StringProperty('')
    all_fields_required_err = StringProperty('')
    unknwn_err = StringProperty('')
    student_reg_db_err = StringProperty('')
    cancle_btn_txxt = StringProperty('')
    continue_btn_tex = StringProperty('')
    nw_std_will_be_added__ = StringProperty('')
    language = StringProperty('')
    variuse_options = StringProperty("")
    other_info_fld_txt_lbl = StringProperty('')
    registered_successflly = StringProperty('')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.get_vals()
        self.create_objects()
        self.set_cschool()
        self.set_cclass()
        

    def create_objects(self):
        self.db = MysqlDatabase()
        self.success_sound = SoundLoader.load(self.resourse_path("assets/notessavebtn.wav"))
        self.failure_sound = SoundLoader.load(self.resourse_path("assets/errorbtn1.wav"))
        self.req_sound = SoundLoader.load(self.resourse_path("assets/req_sound.wav"))

        self.gen_font_size = self.db.get_config_value('font_size')
        self.current_volume_slider_value = self.db.get_config_value('sound_volume')
        self.volume_slider_value = math.ceil(float(self.db.get_config_value('sound_volume')) * 100)
       
        self.countrycode = "+237"
      
        if self.language == 'Français': ##text == 'Oui'
            istrsfer_opt_list = ["Oui", "Non"]
            gender_opt_list = ["homme", "Femme"]
            self.convertto_text = ["Convertir en fichier PDF", "Convertir en fichier texte", "Créer des données CSV ou de table"]
            self.note_fmt_text = ['texte brut', 'table']
            self.audience_list = ['Enseignants', 'Parents', 'Ingénieurs SchoolMan']
            self.notifi_status_list = ['Aucune', 'urgente', 'Rappel', 'Note sérieuse', 'Avertissement']
            self.font_size_list = ["minuscule", "petite", "Douleur moyenne", "grande", "grandes"]
        else:
            istrsfer_opt_list = ["Yes", "No"]
            gender_opt_list = ["male", "female"]
            self.convertto_text = ['Convert to PDF file','Convert to Text file', 'Create CSV or Table data']
            self.note_fmt_text = ['plain text', 'table']
            self.audience_list = ['teachers', 'parents', 'parents owing fees', 'developers']
            self.notifi_status_list = ['None', 'Urgent', 'Reminder', 'Seriouse Note', 'Warning']
            
            self.font_size_list = ['tiny', 'small', 'medium', 'big', 'large']
         ################

        gender_opts = [
            {"viewclass": "OneLineListItem",
              "text": f"{form}",
              "height": dp(40),
              "on_release": lambda x=form: self.set_gender(x),
             } for form in gender_opt_list
        ]
       
        
        self.gender_view = MDDropdownMenu(
            items = gender_opts,
            width_mult = 4,)

        ###############

        ################
        
        istrnsfer_opts = [
            {"viewclass": "OneLineListItem",
              "text": f"{form}",
              "height": dp(40),
              "on_release": lambda x=form: self.set_is_transfer_case(x),
             } for form in istrsfer_opt_list
        ]
       
        
        self.istransfer_case_view = MDDropdownMenu(
            items = istrnsfer_opts,
            width_mult = 4,)

        ###############

        

    def get_vals(self):
        if self.language == 'Français':
            self.s_f_name_lbl = "Prénom: "
            self.s_l_name_lbl = "Nom: "
            self.shealth_lbl = "Situation sanitaire: "
            self.ssex_lbl = "Genre: "
            self.sdob_lbl = "Date de naissance: "
            self.place_ob_lbl = "Lieu de naissance: "
            self.sfathername_lbl = "Nom du père: "
            self.sfatheroccupatn_lbl = "Profession du père: "
            self.sfathercontact_lbl = "Contact du père: "
            self.smothername_lbl = "Nom de la mère: "
            self.smotheroccupatn_lbl = "la profession de la mère ;: "
            self.smothercontact_lbl = "contact de la mère: "
            self.sresidence_lbl = "résidente: "
            self.sistransfercase_lbl = "Y a-t-il un certificat de transfert ?: "
            self.sreasonsons_fortransr_lbl = "Raisons du transfert: "
            self.seasonsons_fortransr_txt_box = 'Requis pour la boîte de transfert'
            self.stotal_registration_lbl = "Inscription: "
            self.stotal_paid_lbl = "Total payé: "
            self.snamessfbalance_lbl = "Équilibre: "
            self.my_nte_lble_t_hm_btn = "Inscrire les étudiants"
            self.ssfbalance_lbl = "Équilibre: "
            self.series_lbl = "Option: "
            self.sdob_txt_box = 'f: yyyy-mm-dd'
            self.ctable = "classe" #table should be one of the class in school
            self.cschool = "école"
            self.select_kls_txt_err = "Veuillez sélectionner un cours"
            self.swlect_gender = "Veuillez sélectionner le sexe"
            self.all_fields_required_err = "Tous les entrées sont obligatoires"
            self.unknwn_err = "Une erreur inconnue s’est produite"
            self.student_reg_db_err = "Database error: Maybe a student exists with this id already"
            self.cancle_btn_txxt = "ANNULER"
            self.continue_btn_tex = "CONTINUER"
            self.nw_std_will_be_added__ = 'Un nouvel élève sera ajouté avec'
            self.gender = "Genre"
            self.istransfer_case_btn_txt = 'Non'
            self.regist_std_btn_txt = "REGISTRE"
            self.varse_opt_fld_txt_lbl = "Tapez dans l'option (exactement)"
            self.other_info_fld_txt_lbl = "Autres Information"
            self.registered_successflly = 'Enregistré avec succès'
       
        else:
            self.s_f_name_lbl = "First Name: "
            self.s_l_name_lbl = "Last Name: "
            self.shealth_lbl = "Health situation: "
            self.ssex_lbl = "Sex: "
            self.sdob_lbl = "Date of Birth: "
            self.place_ob_lbl = "Place of Birth: "
            self.sfathername_lbl = "Father`s name: "
            self.sfatheroccupatn_lbl = "Father`s occupation: "
            self.sfathercontact_lbl = "Father`s Contact: "
            self.smothername_lbl = "Mother`s name: "
            self.smotheroccupatn_lbl = "mother`s occupation: "
            self.smothercontact_lbl = "mother`s contact: "
            self.sresidence_lbl = "Residence: "
            self.sistransfercase_lbl = "Is there a transfer certificate?: "
            self.sreasonsons_fortransr_lbl = "reasons for transfer: "
            self.seasonsons_fortransr_txt_box = 'required for transfer case'
            self.stotal_registration_lbl = "Registration: "
            self.stotal_paid_lbl = "Total paid: "
            self.snamessfbalance_lbl = "Balance: "
            self.my_nte_lble_t_hm_btn = "Register Students"
            self.ssfbalance_lbl = "Balance: "
            self.series_lbl = "Option: "
            self.sdob_txt_box = 'f: yyyy-mm-dd'
            self.ctable = "class" #table should be one of the class in school
            self.cschool = "School"
            self.select_kls_txt_err = "Please Select a Class"
            self.swlect_gender = "Please Select gender"
            self.all_fields_required_err = "All fields are required"
            self.unknwn_err = "Unknown error occured"
            self.student_reg_db_err = "Database error: Maybe a student exists with this id already"
            self.cancle_btn_txxt = "CANCEL"
            self.continue_btn_tex = "CONTINUE"
            self.nw_std_will_be_added__ = 'A new student will be added with'
            self.gender = "Gender"
            self.istransfer_case_btn_txt = 'No'
            self.regist_std_btn_txt = "REGISTER"
            self.varse_opt_fld_txt_lbl = "Type in Option (exactly)"
            self.other_info_fld_txt_lbl = "Other Infor"
            self.registered_successflly = 'registered succesfully'
    
         
    def show_gender(self, button):
        self.gender_view.caller = button
        self.gender_view.open()

    def show_tranfercase(self, button):
        self.istransfer_case_view.caller = button
        self.istransfer_case_view.open()

    def set_cschool(self, *args):
        schools = []
        
        #for s in self.school_avail_opt_list:
        #    schools.append(s[0])

        schools = ["Grammar", "Technical", "Commercial"]
        schll_obj = [
            {"viewclass": "OneLineListItem",
              "text": f"{school}",
              "height": dp(40),
              "on_release": lambda x=school: self.set_school_callback(x),
             } for school in schools
        ]
        self.current_schholl = MDDropdownMenu(
            items = schll_obj,
            width_mult = 4,
        )
    def set_cclass(self, *args):
        
        class_list = []

        #for c in self.avail_kls_list:
        #    class_list.append(c[0])

        class_list = ["Form one", "Form two", "Form three", "Form four", "Form five", "Lower Sixth Art", "Lower Sixth Science", "Lower sixth", "Upper sixth Art", "Upper sixth Science", "Upper sixth"]

        classes = [
            {"viewclass": "OneLineListItem",
              "text": f"{form}",
              "height": dp(40),
              "on_release": lambda x=form: self.set_class_callback(x),
             } for form in class_list
        ]
        self.current_class = MDDropdownMenu(
            items = classes,
            width_mult = 4,
        )


    def set_school_callback(self, text):
        self.current_schholl.dismiss()
        self.cschool = text
        if text == "Grammar":
            self.schl_lett = 'g'
        elif text == "Technical":
            self.schl_lett = 't'
        elif text == "Commercial":
            self.schl_lett = 'c'

        if self.language == 'Français':
            self.ctable = "classe"
        else:
            self.ctable = "class"
        self.cclass_id = ""
        self.set = ''

        self.db.set_config('current_school_let', self.schl_lett)

        self.set_cclass()
        self.set_cschool()

        #self.view_table()

    def set_class_callback(self, text):
        try:
            self.current_class.dismiss()
        except Exception:
            pass
        self.cclass = text
        self.ctable = text
        if text == "Form one":
            self.cclass_id = f"form1{self.schl_lett}"
            self.stdt_id_prefix_val = f"f1{self.schl_lett}"
        if text == "Form two":
            self.cclass_id = f"form2{self.schl_lett}"
            self.stdt_id_prefix_val = f"f2{self.schl_lett}"
        if text == "Form three":
            self.cclass_id = f"form3{self.schl_lett}"
            self.stdt_id_prefix_val = f"f3{self.schl_lett}"
        if text == "Form four":
            self.cclass_id = f"form4{self.schl_lett}"
            self.stdt_id_prefix_val = f"f4{self.schl_lett}"
        if text == "Form five":
            self.cclass_id = f"form5{self.schl_lett}"
            self.stdt_id_prefix_val = f"f5{self.schl_lett}"
        if text == "Lower sixth":
            self.cclass_id = f"form6{self.schl_lett}"
            self.stdt_id_prefix_val = f"f6{self.schl_lett}"
        if text == "Upper sixth":
            self.cclass_id = f"form7{self.schl_lett}"
            self.stdt_id_prefix_val = f"f6{self.schl_lett}"

        if text == "Lower Sixth Art":
            self.cclass_id = f"form6a{self.schl_lett}"
            self.stdt_id_prefix_val = f"f6{self.schl_lett}"

        if text == "Lower Sixth Science":
            self.cclass_id = f"form6s{self.schl_lett}"
            self.stdt_id_prefix_val = f"f6{self.schl_lett}"

        if text == "Upper sixth Art":
            self.cclass_id = f"form7a{self.schl_lett}"
            self.stdt_id_prefix_val = f"f6{self.schl_lett}"
        if text == "Upper sixth Science":
            self.cclass_id = f"form7s{self.schl_lett}"
            self.stdt_id_prefix_val = f"f6{self.schl_lett}"


        self.set = ''
        #self.view_table()

    def show_class_table(self, button):
        self.current_class.caller = button
        self.current_class.open()

    def show_school_table(self, button):
        self.current_schholl.caller = button
        self.current_schholl.open()


    def set_is_transfer_case(self, text):
        self.istransfer_case_view.dismiss()

        self._istrfr_btn_id.text = text
        if text == 'Yes' or text == 'Oui':
            self.istransfercase = 1
            self.reasontranfrdisabled = 0
            self._reasonftrfr_id.disabled = False
        else:
            self.istransfercase = 0
            self.reasontranfrdisabled = 1
            self._reasonftrfr_id.disabled = False

    def set_gender(self, text):
        self.gender = text
        self._student_sex_id.text = text
        try:
            self.gender_view.dismiss()
        except Exception:
            pass

    def ini_insert_into_students_table(self,*args):
        
        flag = True
        self.has_all_required_fields = (self._studentfname_id.text).strip() != "" and (self._studentlname_id.text).strip() != "" and (self._stdt_dob_id.text).strip() != ""

        _massage = f"{self.nw_std_will_be_added__}"
        
        self.reg_stdtegedailog = None

        if (self.ctable != "class" and self.cschool != "School") and (self.ctable != "classe" and self.cschool != "école"):
            if (self._student_sex_id.text).strip() != "Gender":
                if self.has_all_required_fields:
                    if flag:
                        if self.reg_stdtegedailog is None:
                            self.reg_stdtegedailog = MDDialog(
                                text = _massage,
                                radius=[20, 7, 20, 7],
                                buttons = [
                                    MDFlatButton(
                                        text = self.cancle_btn_txxt,
                                        theme_text_color='Custom',
                                        on_release = self.closereg_stdt_dialog,
                                        ),
                                    MDFlatButton(
                                        text = self.continue_btn_tex,
                                        theme_text_color='Custom',
                                        on_release = self.register_student,
                                        )
                                    ],
                                )
                            self.reg_stdtegedailog.open()
                            self.play_requ_sonud()
                    else:
                        self.sussess_dialog(self.unknwn_err)
                        self.play_fail_sound()
                
                else:
                    self.sussess_dialog(self.all_fields_required_err)
                    self.play_fail_sound()
            else:
                self.sussess_dialog(self.swlect_gender)
                self.play_fail_sound()
    
        else:  
            self.sussess_dialog(self.select_kls_txt_err)
            self.play_fail_sound()

    def closereg_stdt_dialog(self, obj):
        if self.reg_stdtegedailog is not None:
            self.reg_stdtegedailog.dismiss()

    def register_student(self, *args):
        if self.language == 'Français':
            invalid_number_lb_text = "Veuillez vous assurer que les coordonnées du père et de la mère sont valides ! Vous pouvez entrer avec l'indicatif du pays."
        else:
            invalid_number_lb_text = "Please make sure the father's contact and mother's contacts are valid! you can enter with the contry code"

        valid_number = True
        if self.reg_stdtegedailog is not None:
            self.reg_stdtegedailog.dismiss()

        fnumb = (self._fthr_cntct_id.text).strip()
        fnum = ''
        if len(fnumb) > 0:
            if fnumb[0] == '+':

                fnum = fnumb #self.numb[1:]
                try:
                    for var in fnum[1:]:
                        int(var)      
                except Exception:
                    valid_number = False
            else:
                fnum =((self.countrycode) + fnumb)
                try:
                    for var in fnum[1:]:
                        int(var)
                except Exception:
                    valid_number = False 

        mnumb =  (self._mthr_cntct_id.text).strip()
        mnum = ''
        if len(mnumb) > 0:
            if mnumb[0] == '+':

                mnum = mnumb #self.numb[1:]
                try:
                    for var in mnum[1:]:
                        int(var)      
                except Exception:
                    valid_number = False
            else:
                mnum =((self.countrycode) + mnumb)
                try:
                    for var in mnum[1:]:
                        int(var)
                
                except Exception:
                    valid_number = False
   
        if valid_number:
            #try:
            fields = "first_name, last_name, health_situation, sex, date_of_birth, place_of_birth, father_name, father_occupation, mother_name, mother_occupation, father_contact, mother_contact, is_transfer_case, reason_for_transfer, klass, student_series, date_of_adm, Residents, other_infor"
            values = f"'{self._studentfname_id.text}', '{self._studentlname_id.text}', '{self._sudent_health_id.text}', '{self._student_sex_id.text}', '{self._stdt_dob_id.text}', '{self._std_pob_id.text}', '{self._fthr_name_id.text}', '{self._fthr_occptn_id.text}', '{self._mthr_name_id.text}', '{self._mthr_occptn_id.text}', '{fnumb}', '{mnumb}', {int(self.istransfercase)}, '{self._reasonftrfr_id.text}', '{self.cclass_id}', '{self._varse_opt_btn_id.text}', '{datetime.now()}', '{self._residce_id.text}', '{self._other_info_id.text}'"

            self.db.insert_into_table('csvstudents', fields, values)

            self.sussess_dialog(f"{self._studentfname_id.text} {self.registered_successflly}")
            self.play_succ_sound()
            self.clear_data()
            self.get_vals()
            #except Exception:
            #    self.sussess_dialog(self.student_reg_db_err)
            #    self.play_fail_sound()
        else:
            self.sussess_dialog(invalid_number_lb_text)

    def clear_data(self):
        self._studentfname_id.text = "" 
        self._studentlname_id.text = "" 
        self._sudent_health_id.text = ""
        
        self._stdt_dob_id.text = ""
        self._std_pob_id.text = ""
        self._fthr_name_id.text = ""
        self._fthr_occptn_id.text = ""
        self._mthr_name_id.text = ""
        self._mthr_cntct_id.text = ""
        self._fthr_cntct_id.text = ""
        self._residce_id.text = ""
        self._mthr_occptn_id.text = ""
        
        self._reasonftrfr_id.text = ''
     
        self.pic_path = ""
      
        self._istrfr_btn_id.text = "No"
        self.istransfercase = 0

        if self.language == 'Français':
            self.ctable = "classe"
            self.cschool = "école"
           # self.register_student_box.ids._student_sex_id.text = ""
        else:
            self.ctable = "class" 
            self.cschool = "School"
         #   self.register_student_box.ids._student_sex_id.text = "Sex"
 
    def play_requ_sonud(self):

        if self.req_sound:
            self.req_sound.volume = self.current_volume_slider_value
            self.req_sound.play()
        #except Exception:
        #    pass

    def play_succ_sound(self):
        #try:
        if self.success_sound:
            self.success_sound.volume = self.current_volume_slider_value
            self.success_sound.play()
        #except Exception:
        #    pass

    def play_fail_sound(self):
        if self.failure_sound:
            #try:
            self.failure_sound.volume = self.current_volume_slider_value
            self.failure_sound.play()
            #except Exception:


    def sussess_dialog(self, msssge):
        self.succesdialog = None
        if self.succesdialog is None:
            self.succesdialog = MDDialog(
                text = msssge,
                radius=[20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'Ok',
                        theme_text_color = 'Custom',
                        on_release = self.closesuccdialog,
                        )
             
                    ],
              
                )
            self.succesdialog.open()

    def closesuccdialog(self, obj):
        if self.succesdialog is not None:
            self.succesdialog.dismiss()

    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)

    
class StudentClassView(ThreeLineAvatarListItem):
    manager = ObjectProperty()
    language = StringProperty('')
    tag = StringProperty("")
    id = StringProperty("")
    student_id = StringProperty("")
    f_name = StringProperty("")
    l_name = StringProperty("")
    student_series = StringProperty("")
    gen_font_size = StringProperty('18sp')
    tchar_font_size = StringProperty('18sp')
    bchar_font_size = StringProperty('15sp')
    photo = StringProperty('')
    ##
    loading_prgrs_lbl_txt = StringProperty("")
    st_details_ttle_lbl_txt = StringProperty("")
   

    field_sch_id = StringProperty('')
    field_first_name = StringProperty('')
    field_last_name = StringProperty('')
    field_gender = StringProperty('')
    field_full_name = StringProperty('')
    field_student_id = StringProperty('')
    field_date_of_birth = StringProperty('')
    field_place_of_birth = StringProperty('')
    field_father_name = StringProperty('')
    field_father_contact = StringProperty('')
    field_mother_name = StringProperty('')
    field_mother_contact = StringProperty('')
    field_klass = StringProperty('')
    field_student_series = StringProperty('')
    field_date_of_adm = StringProperty('')
    field_fees_paid= StringProperty('')
    field_is_fee_completed= StringProperty('')
    field_fees_owed = StringProperty('')
    field_residence= StringProperty('')
    field_admission_number= StringProperty('')
    field_blacklisted = StringProperty('')
    field_edit_fee = StringProperty("")
    field_fee_receiver_name = StringProperty("")
    field_amt_in_fgr_received = StringProperty("")
    field_amt_in_word_received = StringProperty("")
    field_completed = StringProperty("")
    field_fee_left = StringProperty('')
    field_depositor_sign_ = StringProperty('')
    edit_fee_lbl_txt = StringProperty("")
    edit_fee_btn_text = StringProperty('')
    field_blacklist_stdt = StringProperty("")
    blacklist_stdt_lbl_txt = StringProperty("")
    blacklist_stdt_btn_text = StringProperty("")
    delete_stdt_btn_text = StringProperty('')
    current_class_id = StringProperty('')
    current_class_name = StringProperty('None')
    current_class_moto = StringProperty('None')
    current_school_fee_value = NumericProperty(0)
    current_student_id = StringProperty('')
    current_student_name = StringProperty('')
    c_stdt_fee_paid = StringProperty('')
    c_stdt_fee_owed = StringProperty('')
    c_student_web_id = NumericProperty(0)
    c_new_fee_paid = NumericProperty(0) #owed
    c_new_fee_balance = NumericProperty(0) #owed
    c_is_fee_complte = BooleanProperty(0)
    admin_id = StringProperty('')
    field_burser_sign_ = StringProperty('')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.db = MysqlDatabase()
        self.get_vals()
        self.inst_widgets()
        
    def get_vals(self):
        self.countrycode = "+237"
        self.apikey2 = self.db.get_config_value("apik")
        self.acc_token = self.db.get_config_value("acc")
        self.schol_id = self.db.get_config_value("admin_school_id")
        self.admin_id = self.db.get_config_value("authenticated_user_id")

        
        
        if self.language == 'Français':
            self.st_details_ttle_lbl_txt = "INFORMATIONS DÉTAILLÉES"
            self.field_sch_id = "Identifiant de l'école"
            self.field_first_name = "Prénom"
            self.field_gender= "Genre"
            self.field_full_name = "Nom de l'étudiant"
            self.field_student_id = "Identifiant de l'étudiant"
            self.field_last_name = "Nom de famille"
            self.field_date_of_birth = "Date de naissance"
            self.field_place_of_birth = "Lieu de naissance"
            self.field_father_name = "Nom du père"
            self.field_father_contact = "Contact du père"
            self.field_mother_name = "Nom de la mère"
            self.field_mother_contact = "Contact de la mère"
            self.field_klass = "Classe"
            self.field_student_series = "Option"
            self.field_date_of_adm = "Date d'admission"
            self.field_fees_paid= "Total des frais payés"
            self.field_is_fee_completed= "Frais complétés"
            self.field_fees_owed = "Frais dus"
            self.field_residence= "Résidence"
            self.field_admission_number= "Numéro d'admission"
            self.field_blacklisted = "Sur liste noire"
            self.field_edit_fee = "Payer des frais"
            self.field_fee_receiver_name = "Reçu de"
            self.field_amt_in_fgr_received = "Montant reçu"
            self.field_amt_in_word_received = "Montant en lettres reçu"
            self.field_completed = "terminée"
            self.field_fee_left = "Frais restant"
            self.field_depositor_sign_ = "Signature du déposant"
            self.field_burser_sign_ = "Signature du percepteur"
            self.edit_fee_lbl_txt = "Valeur"
            self.edit_fee_btn_text = "ajouter"
            self.field_blacklist_stdt = "liste noire"
            self.blacklist_stdt_lbl_txt = "Raisons"
            self.blacklist_stdt_btn_text = "liste noire"
            self.delete_stdt_btn_text = "Supprimer" 
        else:
            self.st_details_ttle_lbl_txt = "DETAILS INFORMATION"
            self.field_sch_id = "School id"
            self.field_first_name = "First name"
            self.field_last_name = "Last name"
            self.field_gender= "Gender"
            self.field_full_name = "Student's name"
            self.field_student_id = "Student's id"
            self.field_fee_receiver_name = "Received from"
            self.field_completed = "Completed"
            self.field_amt_in_fgr_received = "Amount received"
            self.field_amt_in_word_received = "Amount in words received"
            self.field_date_of_birth = "Date of birth"
            self.field_place_of_birth = "Place of birth"
            self.field_father_name = "Father's name"
            self.field_father_contact = "Father's contact"
            self.field_mother_name = "Mother's name"
            self.field_mother_contact = "Mother's contact"
            self.field_klass = "Class"
            self.field_student_series = "Option"
            self.field_date_of_adm = "Date of admission"
            self.field_fees_paid= "Total fees paid"
            self.field_is_fee_completed= "Fees completed"
            self.field_fees_owed = "Fees owing"
            self.field_residence= "Residence"
            self.field_admission_number= "Admission number"
            self.field_blacklisted = "Blacklisted"
            self.field_edit_fee = "Pay fees"
            self.field_fee_left = "Fee left"
            self.field_depositor_sign_ = "Depositor's signature"
            self.field_burser_sign_ = "Burser's signature"
            self.edit_fee_lbl_txt = "Value"
            self.edit_fee_btn_text = "add"
            self.field_blacklist_stdt = "Blacklist student"
            self.blacklist_stdt_lbl_txt = "Reasons"
            self.blacklist_stdt_btn_text = "blacklist"
            self.delete_stdt_btn_text = "Delete"

    def inst_widgets(self):
        
        self.success_sound = SoundLoader.load(self.resourse_path("assets/notessavebtn.wav"))
        self.failure_sound = SoundLoader.load(self.resourse_path("assets/errorbtn1.wav"))
        self.req_sound = SoundLoader.load(self.resourse_path("assets/req_sound.wav"))
        self.modal_view = ModalView(auto_dismiss=False, padding=dp(3), anchor_y="top", top=.1,  size_hint=(.8, .85))
      
        self.progressbox = MDBoxLayout(MDLabel(id = '_progre_lbl_txt_id', text= self.loading_prgrs_lbl_txt , pos_hint={"center_x": .5}, font_size='35sp', halign='center', ),
                            md_bg_color="white",        
                            orientation="vertical",
                            padding = '35dp'
                        )
        
        

    def student_details(self, obj):
        self.modal_view.clear_widgets()
        """self.c_student_web_id = int(obj.id)
        self.current_class_id = obj.klass
        self.current_student_id = obj.student_id
        self.current_student_name = f"{obj.f_name} {obj.l_name}"
        self.c_stdt_fee_owed  = obj.fees_owed
        self.c_stdt_fee_paid= obj.fees_paid"""
        
        std = self.db.query_single_row('students', "*", f"student_id = '{self.student_id}'")
        
      
        self.f_name = std[2]
        self.l_name = std[3]
        self.sex = std[5]
        self.date_of_birth = std[6]
        self.place_of_birth = std[7]
        self.father_name = std[8]
        self.father_contact = std[12]
        self.mother_name = std[10]
        self.mother_contact = std[13]
        self.klass = std[16]
        self.student_series = std[17]
        self.date_of_adm = std[18]
        self.fees_paid = str(std[19])
        self.fees_owed = str(std[21])
        self.residence = std[22]
        self.admission_number = std[23]

        self.c_student_web_id = int(obj.id)
        self.current_class_id = self.klass
        self.current_student_id = obj.student_id
        self.current_student_name = f"{obj.f_name} {obj.l_name}"
        self.c_stdt_fee_owed  = self.fees_owed
        self.c_stdt_fee_paid= self.fees_paid

        if str(std[20]) == '1':
            self.is_fee_completed = 'Yes'
        else:
            self.is_fee_completed = 'No'

        if str(std[25]) == '1':
            self.blacklisted = 'Yes'
        else:
            self.blacklisted = 'No'

        #try:
        klass_fee_structr = self.db.query_single_row('fee_structure', '*', f"klass_id = '{self.current_class_id}'") 
        #except Exception:
        #    pass

        if klass_fee_structr is not None:
            self.current_school_fee_value = klass_fee_structr[3] + klass_fee_structr[4]

            self.st_details_ttle_lbl_txt = f"{obj.f_name}: {obj.f_name}"
            
            self.parent_bx_lyt = MDBoxLayout(md_bg_color="white", orientation="vertical", padding = '35dp',)
                                                
            self.ttle_bar_bx_lyt = MDBoxLayout(MDLabel(id = '_st_det_title_txt_id', text= self.st_details_ttle_lbl_txt , pos_hint = {"center_y": .5}, font_size='25sp', halign='center', ), MDIconButton(icon = "close", icon_size = "27sp",pos_hint = {'center_x': 0.9, 'center_y': 0.95}, theme_icon_color = 'Custom', icon_color = 'red',on_release = self.dismiss_modal_view),  md_bg_color="white",  orientation="horizontal", size_hint_y = .1, padding = '35dp',)
            self.chld1_bx_lyt = MDBoxLayout( md_bg_color="white", orientation="horizontal", padding = '15dp', )   
                                
            self.left_lyt = MDBoxLayout(MDLabel(id = '_st_schl_id_id', text= f"{self.field_sch_id}: {obj.student_id}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_f_name_id', text= f"{self.field_first_name}: {obj.f_name}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_l_name_id', text= f"{self.field_last_name}: {obj.l_name}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_sex_id', text= f"{self.field_gender}: {self.sex}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_date_of_birth_id', text= f"{self.field_date_of_birth}: {self.date_of_birth}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_place_of_birth_id', text= f"{self.field_place_of_birth}: {self.place_of_birth}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_father_name_id', text= f"{self.field_father_name}: {self.father_name}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_father_contact_id', text= f"{self.field_father_contact}: {self.father_contact}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_mother_name_id', text= f"{self.field_mother_name}: {self.mother_name}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_mother_contact_id', text= f"{self.field_mother_contact}: {self.mother_contact}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_klass_id', text= f"{self.field_klass}: {self.klass}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_student_series_id', text= f"{self.field_student_series}: {self.student_series}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_date_of_adm_id', text= f"{self.field_date_of_adm}: {self.date_of_adm}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_fees_paid_id', text= f"{self.field_fees_paid}: {self.fees_paid}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_is_fee_completed_id', text= f"{self.field_is_fee_completed}: {self.is_fee_completed}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_fees_owed_id', text= f"{self.field_fees_owed}: {self.fees_owed}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_residence_id', text= f"{self.field_residence}: {self.residence}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_admission_number_id', text= f"{self.field_admission_number}: {self.admission_number}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                                        MDLabel(id = '_st_blacklisted_id', text= f"{self.field_blacklisted}: {obj.blacklisted}" , pos_hint={"center_x": .5}, font_size='25sp', halign='left',),
                            
                                md_bg_color="white",        
                                orientation="vertical",
                                padding = '35dp',
                                            )
            self.right_lyt = MDBoxLayout(Image(source=obj.photo, ),
                                        md_bg_color="white", 
                                        orientation="vertical",
                                        padding = '35dp',
                                    )
            self.edit_fee_bx = MDBoxLayout(MDLabel(text= f"{self.field_edit_fee}" , adaptive_width = True, pos_hint={"center_x": .5}, font_size='25sp', halign='left',), Item(id="_edit_fee_txfld_id", hint_text= self.edit_fee_lbl_txt, font_size = self.bchar_font_size, text_color_focus = "black", mode = 'rectangle', size_hint_x = .3, pos_hint={"center_y": .5}, text_color_normal = "black"), Item(id="_receiver_name_txfld_id", hint_text= self.field_fee_receiver_name, font_size = self.bchar_font_size, text_color_focus = "black", mode = 'rectangle', size_hint_x = .3, pos_hint={"center_y": .5}, text_color_normal = "black"), Item(id="_amt_in_word_txfld_id", hint_text= self.field_amt_in_word_received, font_size = self.bchar_font_size, text_color_focus = "black", mode = 'rectangle', size_hint_x = .3, pos_hint={"center_y": .5}, text_color_normal = "black"), MDRaisedButton(id="_edit_fee_btn_id", text=self.edit_fee_btn_text, theme_text_color = "Custom", text_color = "blue", size_hint_x=(.6), pos_hint={"center_y": .5}, on_release = self.ini_add_fee_view), md_bg_color="white", orientation="vertical", spacing = '15dp', )
            self.blacklist_bx = MDBoxLayout(MDLabel(text= f"{self.field_blacklist_stdt}" , adaptive_width = True, pos_hint={"center_x": .5}, font_size='25sp', halign='left',), Item(id="_edit_fee_txfld_id", hint_text= self.blacklist_stdt_lbl_txt, font_size = self.bchar_font_size, text_color_focus = "black", mode = 'rectangle', size_hint_x = .3, pos_hint={"center_y": .5}, text_color_normal = "black"), MDRaisedButton(id="_edit_fee_btn_id", text=self.blacklist_stdt_btn_text, theme_text_color = "Custom", text_color = "blue", size_hint_x=(.6), pos_hint={"center_y": .5}, on_release = self.blacklist_student_view), md_bg_color="white", orientation="horizontal", spacing = '15dp', )
            self.other_stdt_action_btn_bx = MDBoxLayout(MDRaisedButton(id="_delete_stdt_btn_id", text=self.delete_stdt_btn_text, theme_text_color = "Custom", text_color = "blue", size_hint_x=(.6), pos_hint={"center_y": .5}, on_release = self.delete_student_view), md_bg_color="white", orientation="horizontal", spacing = '15dp', )
            self.right_lyt.add_widget(self.edit_fee_bx)
            self.right_lyt.add_widget(self.blacklist_bx)
            self.right_lyt.add_widget(self.other_stdt_action_btn_bx)
                                    
            self.chld1_bx_lyt.add_widget(self.left_lyt)
            self.chld1_bx_lyt.add_widget(self.right_lyt)
            self.parent_bx_lyt.add_widget(self.ttle_bar_bx_lyt)
            self.parent_bx_lyt.add_widget(self.chld1_bx_lyt)

            self.modal_view.add_widget(self.parent_bx_lyt)
            self.modal_view.open()
        else:
            print("self.current_class_id: ", self.current_class_id, "klass_fee_structr: ", klass_fee_structr)
            self.gen_dialog_view("There was an error getting the student's details!")

    def ini_add_fee_view(self, *args):
        flag = True
        
        try:
            self.c_new_fee_paid = float(self.edit_fee_bx.ids._edit_fee_txfld_id.text) + float(self.c_stdt_fee_paid)
            self.c_new_fee_balance = float(self.current_school_fee_value) - (self.c_new_fee_paid)

            if self.c_new_fee_balance <= 0:
                self.c_is_fee_complte = 1
            else:
                self.c_is_fee_complte = 0
        except Exception:
            flag = False
        if self.language == 'Français':
            all_fields_gvn_err_msg = "Toutes les valeurs requises"
            valeu_err_msg = "La valeur des frais n'accepte que des chiffres."
            accpt_msg = "Confirmer"
            decln_msg = "Fermer"
            exceeded_fee_val = "Erreur : frais dépassés"
            fee_add_msg = f"{self.current_class_id} frais: {self.current_school_fee_value}. \n{self.current_student_name} payée: {self.c_stdt_fee_paid}, \nÉquilibre: {self.c_stdt_fee_owed}. \n\nNouvelle valeur payée: {self.edit_fee_bx.ids._edit_fee_txfld_id.text}, \nNouvelle Équilibre: {self.c_new_fee_balance}"

        else:
            all_fields_gvn_err_msg = "All fields required"
            valeu_err_msg = "The fee value's field accept only Numbers."
            accpt_msg = "Confirm"
            decln_msg = "Close"
            exceeded_fee_val = "Error: Fee exceeded"
            fee_add_msg = f"{self.current_class_id} fee: {self.current_school_fee_value}. \n{self.current_student_name} Paid: {self.c_stdt_fee_paid}, \nBalance: {self.c_stdt_fee_owed}. \n\nNew paid value: {self.edit_fee_bx.ids._edit_fee_txfld_id.text}, \nNew Balance: {self.c_new_fee_balance}"

        all_fields_given = (self.edit_fee_bx.ids._receiver_name_txfld_id.text).strip() != '' and (self.edit_fee_bx.ids._amt_in_word_txfld_id.text).strip() != '' and (self.edit_fee_bx.ids._edit_fee_txfld_id.text).strip() != ''
        if all_fields_given:
            if self.c_new_fee_balance >= 0:
                if flag:
                    if (self.edit_fee_bx.ids._edit_fee_txfld_id.text).strip() != "":
                        self.two_buttons_general_dailog(accpt_msg, decln_msg, fee_add_msg, self.add_fee_view)
                else:
                    self.gen_dialog_view(valeu_err_msg)
            else:
                self.gen_dialog_view(exceeded_fee_val)
        else:
            self.gen_dialog_view(all_fields_gvn_err_msg)

    def add_fee_view(self, *args):
   
        self.closetwobuttndialog()
        params = urllib.parse.urlencode({'fees_paid': self.c_new_fee_paid, 'is_fee_completed': self.c_is_fee_complte, 'fees_owed': self.c_new_fee_balance})
        headers = {
            'Content-type': 'application/x-www-form-urlencoded',
            'Authorization': 'Bearer {token}'.format(token=str(self.acc_token)),
            'x-api-key': f'{self.apikey2}',
            }
        update_in_url = f'http://127.0.0.1:8000/Accounts/update_student/{self.c_student_web_id}/'

        UrlRequest(
            update_in_url, 
            timeout=120,
            #on_progress = self.searching_school,
            req_body = params,
            on_success = self.student_fee_updated_success,
            #on_error = self.school_searched_error,
            req_headers = headers,
            #on_failure = self.school_searched_failure,
            method = 'PATCH',
            
        )

    def student_fee_updated_success(self, f, *args):
        column_val = f"fees_paid = '{self.c_new_fee_paid}', is_fee_completed = {int(self.c_is_fee_complte)}, fees_owed = {self.c_new_fee_balance}"
        cv2i = f"fees_paid = {self.c_new_fee_paid}, is_fee_completed = {int(self.c_is_fee_complte)}, fees_owed = {self.c_new_fee_balance}"

        condition = f"id = {self.c_student_web_id} AND student_id = '{self.current_student_id}'"
        cond2i = f"id = {self.c_student_web_id} AND student_id = {self.current_student_id}"

        self.db.update_table_row('students', column_val, condition)


        #Create command
        fields = "admin_id, school, table_name, table_id, table_id_value, method, condition, column_value, created_date, command_named" #,   
        values = f"'{self.admin_id}', '{self.schol_id}', 'students', 'student_id', '{str(self.current_student_id)}', 'PATCH', '{cond2i}', '{cv2i}', '{datetime.now()}', 'updated {self.current_student_name} fees'" # 
        self.db.insert_into_table('history_command', fields, values)

        if self.language == 'Français':
            sccess_msg = "Les frais ont été mis à jour avec succès."
        else:
            sccess_msg = "Fees Updated"
        toast(sccess_msg)

        self.create_fee_receipt()
        
    '''def send_command(self, *args):
        params ='' #urllib.parse.urlencode({'user': self.admin_id, 'school': self.schol_id, 'table', 'table_id', 'table_id_value', 'method', 'condition', 'column_value', 'created_date', 'expirecreated_date'})
        headers = {
            'Content-type': 'application/x-www-form-urlencoded',
            'Authorization': 'Bearer {token}'.format(token=str(self.access_tok)),
            'x-api-key': f'{self.apikey2}',
            }
        log_in_url = 'http://127.0.0.1:8000/Accounts/commandlistcreate/'
        UrlRequest(
            log_in_url, 
            timeout=60,
            on_success = self.notifi_send_successful,
            on_error = self.notifi_sent_error,
            req_body = params,
            req_headers = headers,
            on_failure = self.notifi_sent_failure,
            on_progress = self.sending_notifi,
        )'''

    
    def blacklist_student_view(self, *args):
        print("Blacklisting stdnt")

    def delete_student_view(self, *args):
        print("deleting student")

    def dismiss_modal_view(self, *args):
        self.modal_view.dismiss()
        self.parent_bx_lyt.clear_widgets()
        self.chld1_bx_lyt.clear_widgets()
        self.right_lyt.clear_widgets()

    def gen_dialog_view(self, mssge):
        self.gen_dialog = None
        if self.gen_dialog is None:
            self.gen_dialog = MDDialog(
                text = mssge,
                radius = [20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'OK',
                        theme_text_color='Custom',
                        on_release = self.closegendialog,
                    ),
                ]
            )
            self.gen_dialog.open()

    def closegendialog(self, *args):
        if self.gen_dialog is not None:
            self.gen_dialog.dismiss()


    def two_buttons_general_dailog(self, accept_mssge, decline_mssg, label_text_mssg, callback):
   
        self.twobuttn_dialog = None
        if self.twobuttn_dialog is None:
            self.twobuttn_dialog = MDDialog(
                text = label_text_mssg,
                radius = [20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = decline_mssg,
                        theme_text_color='Custom',
                       on_release = self.closetwobuttndialog,
                    ),

                    MDFlatButton(
                        text = accept_mssge,
                        theme_text_color='Custom',
                        on_release = callback,
                    ),
                ]
            )
            self.twobuttn_dialog.open()

    def closetwobuttndialog(self,*args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass
        
    def get_admin_user_name(self):
        try:
            return os.getlogin()
        except Exception:
            return None
    
    def create_fee_receipt(self):
        if self.language == 'Français':
            rec_lbl = "Reçu de paiement"
            label = "Étiquette"
            sccess_msg = "Les frais ont été mis à jour avec succès."
            error_msg = "Impossible de créer le reçu en raison d'une erreur inconnue."
            value = "Valeur"
        else:
            sccess_msg = "Fees Updaated"
            error_msg = "Could not create receipt because of an unknown error"
            rec_lbl = "Cash Receipt"
            label = "Label"
            value = "Value"
        if self.get_admin_user_name() != None:
            self.directory = self.resourse_path(f"C:\\Users/{self.get_admin_user_name()}/Documents/SM Admin/Fees receipts/")
        else:
            self.directory = self.resourse_path(f"{pathlib.Path.home() / 'Ducuments'}/SM Admin/Fees receipts/")

        if not os.path.exists(self.directory):
            os.makedirs(self.directory)

        t = datetime.now()
        self.filename = f"fee_receipt_{self.current_student_name}{self.current_student_id}_{t.day}{t.hour}{t.minute}sm.pdf"
        self.file_path = os.path.join(self.directory, self.filename)

        flag =  True
        try:
            if flag:
                pdf = FPDF()
                p_width = pdf.w
                pdf.add_page() 
                pdf.set_margins(10, 10, 20)
                pdf.set_font("Arial", size = 20, style="B") 
                pdf.cell(200, 5, txt = f"{self.current_class_name}", ln = 1, align = 'C')

                pdf.set_font("Arial", size = 7, style="I") 
                pdf.cell(200, 5, txt = f"{self.current_class_moto}", ln = 1, align = 'C')
                #pdf.cell(200, 5, txt = f"Opposite Bocom Fuel Station, 100 metres away from the Tar Mark", ln = 1, align = 'C')

                pdf.set_font("Arial", size = 12, style="I") 
                pdf.cell(200, 5, txt = f"{rec_lbl}", ln = 1, align = 'C')

                pdf.set_font("Arial", size = 7, style="I") 
                pdf.cell(200, 5, txt = f"Date: {str(datetime.now())[:10]}", ln = 1, align = 'R')
                
                
                column_width = [int(p_width/3), int(p_width/2)]

                header= [f'{label}',f'{value}']#ff    f]
                values = [[f'{self.field_full_name}', self.current_student_name], [f'{self.field_student_id}', self.current_student_id], [f'CFA {self.field_fee_receiver_name} frs', f"CFA {self.edit_fee_bx.ids._receiver_name_txfld_id.text} frs"], [f'{self.field_amt_in_word_received}', self.edit_fee_bx.ids._amt_in_word_txfld_id.text], [f'{self.field_amt_in_fgr_received}', f"CFA {self.edit_fee_bx.ids._edit_fee_txfld_id.text} frs" ], [f'{self.field_fee_left}', f"CFA {self.c_new_fee_balance} frs"]]
                #Add header row
                pdf.set_font("Arial", size = 11, style="B")
                for i in range(len(header)):
                    pdf.cell(column_width[i], 5, header[i], border=1,align='C')
                pdf.ln()
                pdf.set_font("Arial", size = 9, style="I")
                for v in values:
                    student_data = [v[0], f"{v[1]}"]
                    for i in range(len(header)):
                        pdf.cell(column_width[i], 5, str(student_data[i]), border=1, align='C')
                    pdf.ln()

                pdf.cell(70, 16, "CFA", border=1, align='C')
                pdf.cell(70, 16, self.edit_fee_bx.ids._edit_fee_txfld_id.text, border=1, align='C')
                pdf.cell(70, 16, "frs", border=1, align='C')
                pdf.ln()

                header_cls_per = [self.field_depositor_sign_, self.field_burser_sign_]
                cls_per_column_width = [p_width/2, p_width/2]

                pdf.set_font("Arial", size = 11, style="B")
                for i in range(len(header_cls_per)):
                    pdf.cell(cls_per_column_width[i], 11, str(header_cls_per[i]), border=1, align='C')
                pdf.ln()

                pdf.set_y(-28)
                pdf.set_font("Arial", size = 8, style="I")
                pdf.cell(p_width - 20, 6, txt = f"@SchoolMAN@", border=0.71, ln = 1, align = 'R')
                pdf.output(self.file_path)

                self.gen_dialog_view(sccess_msg)
                self.clear_data()
        except Exception:
            self.gen_dialog_view(error_msg)
    
    def clear_data(self):
        self.c_student_web_id = 0
        self.current_class_id  = ''
        self.current_student_id = ''
        self.current_student_name = ''
        self.c_stdt_fee_paid = ''
        self.c_stdt_fee_owed = ''
        self.edit_fee_bx.ids._receiver_name_txfld_id.text = ''
        self.edit_fee_bx.ids._amt_in_word_txfld_id.text = ''
        self.edit_fee_bx.ids._edit_fee_txfld_id.text = ''


    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)

def klass_name(self, lang, klass_id):
        kdick = {
            'form1g': ['Form one', 'Grammar'],
            'form2g': ['Form Two', "Grammar",],
            'form3g': ['Form Three', "Grammar",],
            'form4g': ['Form Four', "Grammar",],
            'form5g': ['Form Five', "Grammar",],
            'form6sg': ['Lower sixth science', "Grammar",],
            'form7sg': ['Upper sixth science', "Grammar",],
            'form6ag': ['Lower sixth art', "Grammar",],
            'form7ag': ['Upper sixth art', "Grammar",],

            'form1c': ['Form one', 'Commercial'],
            'form2c': ['Form Two', "Commercial"],
            'form3c': ['Form Three', "Commercial"],
            'form4c': ['Form Four', "Commercial"],
            'form5c': ['Form Five', "Commercial"],
            'form6c': ['Lower sixth', "Commercial"],
            'form7c': ['Upper sixth', "Commercial"],

            'form1t': ['Form one', 'Technical'],
            'form2t': ['Form Two', "Technical"],
            'form3t': ['Form Three', "Technical"],
            'form4t': ['Form Four', "Technical"],
            'form5t': ['Form Five', "Technical"],
            'form6t': ['Lower sixth', "Technical"],
            'form7t': ['Upper sixth', "Technical"],
        }

        kdick = {
            'form1g': ['Form one', 'Grammar'],
            'form2g': ['Form Two', "Grammar",],
            'form3g': ['Form Three', "Grammar",],
            'form4g': ['Form Four', "Grammar",],
            'form5g': ['Form Five', "Grammar",],
            'form6sg': ['Lower sixth science', "Grammar",],
            'form7sg': ['Upper sixth science', "Grammar",],
            'form6ag': ['Lower sixth art', "Grammar",],
            'form7ag': ['Upper sixth art', "Grammar",],

            'form1c': ['Form one', 'Commercial'],
            'form2c': ['Form Two', "Commercial"],
            'form3c': ['Form Three', "Commercial"],
            'form4c': ['Form Four', "Commercial"],
            'form5c': ['Form Five', "Commercial"],
            'form6c': ['Lower sixth', "Commercial"],
            'form7c': ['Upper sixth', "Commercial"],

            'form1t': ['Form one', 'Technical'],
            'form2t': ['Form Two', "Technical"],
            'form3t': ['Form Three', "Technical"],
            'form4t': ['Form Four', "Technical"],
            'form5t': ['Form Five', "Technical"],
            'form6t': ['Lower sixth', "Technical"],
            'form7t': ['Upper sixth', "Technical"],
        }
       
        return kdick
class HomeWindow(MDScreen):
    manager = ObjectProperty(None)
    language = StringProperty('')
    font_size_list = ListProperty([])
    scrn_ttle_txt = StringProperty("")
    src_values = ListProperty([])
    student_list = ListProperty([])
    employee_task_list = ListProperty([])
    scr_a_copy = StringProperty('')
    ctable = StringProperty('')
    cschool = StringProperty('')
    gen_font_size = StringProperty('18sp')
    tchar_font_size = StringProperty('18sp')
    bchar_font_size = StringProperty('15sp')
    school_nametxt = StringProperty('')
    school_moto_txt  = StringProperty('')
    src_by_txt = StringProperty('')
    progressx_text_msg = StringProperty('')
    apikey2 = StringProperty('')
    acc_token = StringProperty('')
    schol_id = StringProperty('')
    volume_slider_value = NumericProperty(30)
    current_volume_slider_value = StringProperty('')
    admin_connect_desription_mssg = StringProperty('')
    admin_code_txtfld_tx_box = StringProperty('')
    admin_password_txtfld_tx_box = StringProperty('')
    connect_btntxt = StringProperty('')
    admin_conn_code = StringProperty('')
    admin_pwd = StringProperty('')
    pending_admin_approval_id = NumericProperty(0)
    fail_attemps = NumericProperty(0)
    fail_attmp_text_message = StringProperty('')
    fail_pwd_or_code = StringProperty('')
    choose_notifi_audience_btn_text = StringProperty('')
    choose_notifi_status = StringProperty('')
    tltl_hnt_t = StringProperty('')
    bdy_nte_hnt_t = StringProperty('')
    note_photo_btn_txt = StringProperty('')
    send_as_advertbtn_txt = StringProperty('')
    write_notifi_lbl_txt = StringProperty('')
    field_title_lbl_txt = StringProperty('')
    value_type_body_lbl_txt = StringProperty('')
    cancle_btn_txxt = StringProperty('')
    save_task_btn_txt = StringProperty('')
    continue_btn_tex = StringProperty('')
    field_converted_successflly__ = StringProperty('')
    filed_close__ = StringProperty('')
    field_failed__ = StringProperty('')
    field_delete__ = StringProperty('')
    field_deleted__ = StringProperty('')
    progressing_lbl_txt = StringProperty('')
    all_fields_required_err = StringProperty('')
    school_profile_pic = StringProperty('')
    database_err = StringProperty('')
    unknwn_err = StringProperty('')
    display_empl_lst_ttle_text = StringProperty('')
    display_craete_notes = StringProperty('')
    generate_time_table_lbl_txt = StringProperty('')
    total_registration_txt_box = StringProperty("")
    stotal_paid_lbl = StringProperty("")
    stotalPaid_txt_box = StringProperty("")
    snamessfbalance_lbl = StringProperty("")
    ssfbalance_lbl = StringProperty("")
    ssfbalance_txt_box = StringProperty("")
    sbusersign_lbl = StringProperty("")
    variuse_options = StringProperty("")
    series_lbl = StringProperty("")
    not_define_fee_err = StringProperty("")
    pic_file_name = StringProperty("")
    file = StringProperty("")
    filename = StringProperty("")
    fileextension = StringProperty("")
    csv_list_data = ListProperty([])
    csv_list_field = ListProperty([])
    recent_created_table_id = StringProperty("")
    table_store_keys = ListProperty([])
    tble = StringProperty("")
    my_text = StringProperty("")
    menu_txt = StringProperty("") 
    t_r_text = StringProperty('')
    registered_successfully_dlg_mssg = StringProperty('')
    register_new_series_btn_txt = StringProperty('')
    gen_reg_successflly = StringProperty('')
    db_err_txt = StringProperty('')
    user_cant_crt_bursr_acct = StringProperty('')
    a_new_subj__ = StringProperty('')
    wih_coef__ = StringProperty('')
    will_be_add__ = StringProperty('')
    coef_err_mssg_txt = StringProperty('')
    select_kls_txt_err = StringProperty('')
    swlect_gender = StringProperty('')
    generate_emp_lst_massage = StringProperty('')
    generate_as_pdf = StringProperty('')
    generate_as_list_btn_txt = StringProperty('')
    generate_as_form_btn_txt = StringProperty('')
    emp_lis_gentd = StringProperty('')
    report_crd_gentd = StringProperty('')
    select_tchr_subj_for_rst_txt = StringProperty('')
    db_errr_rslttxt = StringProperty('')
    seq1seq2_must_be_numbers = StringProperty('')
    registered_successflly = StringProperty('')
    istransfer_case_btn_txt = StringProperty("")
    adm_num_std_reg_frm = StringProperty('')
    regist_std_btn_txt = StringProperty('')
    varse_opt_fld_txt_lbl = StringProperty('')
    create_notesbtntxt = StringProperty('')
    display_reg_stdttxt = StringProperty('')
    display_reg_stdttxt = StringProperty('')
    display_empl_listtxt = StringProperty('')
    gender = StringProperty('')
    pic_path = StringProperty('')
    displayoptions = StringProperty('')
    remote_admins_lbl_txt = StringProperty('')
    export_registered_lbl_txt = StringProperty('')
    use_saved_notification = BooleanProperty(False)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        Logger.info("MenuWindow initialized")
        self.app = App.get_running_app()
        self.success_sound = SoundLoader.load("STORAGE/sounds/notessavebtn.wav")
        self.failure_sound = SoundLoader.load("STORAGE/sounds/errorbtn1.wav")
        self.req_sound = SoundLoader.load(self.resourse_path("assets/req_sound.wav"))
        self.db = MysqlDatabase()
        self.root_path = os.path.expanduser("~")

 
    def on_enter(self, *args):
        self.countrycode = "+237"
        self.get_vals()
        
        self.reload_objects()
        self.instantiate_left_widget_lyouts()
        self.display_left()
        

    def get_vals(self):
        self.fail_attemps = 0
        self.school_nametxt = self.db.get_config_value('admin_school_name')
        self.school_moto_txt = self.db.get_config_value('admin_school_moto')
        self.scrn_ttle_txt = self.db.get_config_value('admin_school_name')

        self.current_volume_slider_value = self.db.get_config_value('sound_volume')
        self.volume_slider_value = math.ceil(float(self.db.get_config_value('sound_volume')) * 100)
        self.apikey2 = self.db.get_config_value("apik")
        self.acc_token = self.db.get_config_value("acc")
        self.schol_id = self.db.get_config_value("admin_school_id")
        self.student_list = self.db.querry_data_all('students', '*')
        self.employee_task_list = self.db.querry_data_all('TchrSkulKlassSubj', '*')
        self.school_profile_pic = self.db.get_config_value('profile_pic')
        self.req_headers = {
            'Content-type': 'application/x-www-form-urlencoded',
            'Authorization': 'Bearer {token}'.format(token=str(self.acc_token)),
            'x-api-key': f'{self.apikey2}',
            }
        
        self.is_admin_created = self.db.get_config_value('is_admin_connected')
        self.has_update_server = self.db.get_config_value('has_updated_server')
        self.admin_conn_code = self.db.get_config_value('admin_user_ac')
        self.admin_tel = self.db.get_config_value('authenticated_user_id')

        self.admin_user_unique_conn_id = self.db.get_config_value('admin_user_conn_unique_id')

        if (int(self.is_admin_created)) and (not int(self.has_update_server)) and (self.admin_user_unique_conn_id != ''):
            self.update_admin_create_server(self.admin_user_unique_conn_id)

        if self.language == 'Français':
            self.src_music_text = 'Rechercher des étudiants'
            self.src_by_txt = "recherché par?"
            self.src_values = ["identifiant unique de l'étudiant", 'Nom', 'classe', 'Série d’étudiants']
            self.scr_a_copy = 'recherche'
            
            self.addteacher = "Enseignant +"
            self.addsubject = "Sujet +"
            self.addoptions = "Option +"

        else:

            self.src_music_text = 'search term'
            self.src_by_txt = 'search-by?'
            self.src_values = ['student id', 'Student name', 'class', 'Option']
            self.scr_a_copy = 'search student'

            self.addteacher = "Teacher +"
            self.addsubject = "Subject +"
            self.addoptions = "Option +"

        if self.language == 'Français':
            self.src_by_txt = "recherché par?"
            self.admin_connect_desription_mssg = "Si la connexion a été initialisée depuis le système principal, entrez le code utilisé et le mot de passe de votre utilisateur pour créer la connexion."
            self.admin_code_txtfld_tx_box = "Code"
            self.admin_password_txtfld_tx_box = "Mot de passe"
            self.connect_btntxt = 'Connecter'
            self.fail_pwd_or_code = "Votre mot de passe ou code est incorrect"
            self.all_fields_required_err = "Tous les entrées sont obligatoires"
            self.write_notifi_lbl_txt = 'Écrire une notification'
            self.value_type_body_lbl_txt = 'Type'
            self.choose_notifi_audience_btn_text = 'Choisir le public'
            self.sent_success_d_text = 'Envoyé'
            self.choose_notifi_status = 'Choisir le statut'
            self.remote_access_error_messg = "Désolé ! Vous n'avez pas activé votre école pour l'accès à distance. Pour ce faire, allez dans les paramètres !"
            self.max_xter_error_mssg = 'Veuillez vérifier le nombre maximum de caractères requis'
            self.fail_web_access = "Échec ! Veuillez vérifier si vous avez des connexions."
            self.remote_access_level_error_messg = "Désolé ! Votre système fonctionne au niveau 1, ce qui ne vous permet pas d'envoyer des notifications."
            self.display_notificatn_lst_ttle_text = 'Notifications'
            self.connection_err_mssge = 'Erreur ! Veuillez vérifier votre connexion Internet.'
            self.connection_fail_mssge = "Non réussi"
            self.field_archive__ = 'Archive'
            self.field_action_successful_ = 'réussie'
            self.invalid_skl_cntct_num_err_mssg = "S'il vous plaît ! Votre numéro de contact semble être invalide."
            self.displaysubject = 'Display Subjects'
            self.display_craete_notes = "Créer des notes"

            self.displayoptions = 'Display Options'
            self.field_title_lbl_txt = 'Title'
            self.field_coef_lbl_txt = "Coefficient du sujet par défaut"
            self.no_data_found_lbl_text = 'No data found!'
            self.invalid_result_data_err = "The following rows were not inserted because they contain invalid data, you can insert the manually"
            self.display_task_btn_txt = 'Display tasks'
            self.delete_taskt_r_text = 'Do you want to delete this task?'
            self.task_deleted = 'Task deleted'
            self.fail_to_delete_task = 'Fail! Maybe this task was deleted already'
            self.field_contact_infor = 'Contact Infor'
            self.field_school_authorisation__ = 'Authorization : '
            self.field_principal_sig__ = 'Principal'
            self.list_of_task_lbl_txt_ttle = 'List of tasks'
            self.asign_a_task_lble_txt_ttl = 'Asign a Task'
            self.list_of_subj_lble_txt_ttle = 'List of Subjects'
            self.list_of_series_lbl_txt_ttl = 'List of Options'
            self.student_reg_db_err = "Database error: Maybe a student exists with this id already"
            self.invalid_csv_line_list_err_mssgs = 'The following lines were not inserted because the values were not well define and so the were flaged as invalid'
            self.invalid_csv_fielf_list_err_mssgs = 'Fields of this csv file are not well defined! open with any text editor and validate if first'
            self.task_assign_err_ = 'Failed: Check to see if the task exists already'
            self.unknwn_err = "Une erreur inconnue s’est produite"
            self.database_err = "Erreur de base de données"
            self.write_about_lbl_txt = 'Write About'
            self.note_photo_btn_txt = 'Photo'
            self.send_as_advertbtn_txt = 'send as school advert.. info..'
            self.shar_public_btn_txt = 'Envoyer'  
            self.public_data_lbl_text = "DONNÉES PUBLICS"  
            self.type_id_lbl_txt = "Tapez le numéro de téléphone de l'enseignant ou sélectionnez 'Enseignant' ci-dessous"
            self.missing_file_err_mssg = "Erreur ! Détails : fichier manquant"
            self.list_subj_cls_coef_lbl_txt = "Coefficients de la classe de sujet"
            self.fee_structure_lbl_txt = "Structure des frais scolaires"
            self.remote_admins_lbl_txt = "Administrateurs à distance"
            self.cancle_btn_txxt = "ANNULER"
            self.save_task_btn_txt = "SAUVEGARDER"
            self.continue_btn_tex = "CONTINUER"
            self.field_failed__ = 'Raté'
            self.field_delete__ = 'Supprimer'
            self.field_deleted__ = 'Supprimé avec succès'
            self.filed_close__ = 'FERMER'
            self.field_converted_successflly__ = "Conversion réussie"
            self.fail_attmp_text_message = "tentatives échouées"
            self.src_values = ["identifiant unique de l'étudiant", 'Nom', 'classe', 'Série d’étudiants']
            self.convertto_text = ["Convertir en fichier PDF", "Convertir en fichier texte", "Créer des données CSV ou de table"]
            self.note_fmt_text = ['Texte brut', 'Table']
            self.menu_list_text  = ['PARAMÈTRES', "Mon Compte"]
    
            if not int(self.is_admin_created):
                self.menu_list_text.append('Se connecter au système scolaire')

            self.scr_a_copy = 'recherche'
            self.ctable = "classe" #table should be one of the class in school
            self.cschool = "école"
            self.generate_time_table_lbl_txt = "Générer un emploi du temps d'enseignement"
            self.email_field__ = "E-mail"
            self.tel_field__ = "Tél"
            self.field_function__ = 'Fonction'
            self.field_adm_form_for = "FORMULAIRE D’ADMISSION POUR LE"
            self.field_class_list_for__ = 'LISTE DE CLASSE POUR'
            self.field_acdmc_yr = 'ANNÉE ACADÉMIQUE'
            self.field_secndry_sectn_ = 'SECTION SECONDAIRE'
          
            self.field_term__ = 'trimestre'
            self.field_values__ = 'Valeurs'
            self.field_pic_path__ = 'Chemin de l’image'
            self.field_date_of_adm__ = 'Date d’admission'
            self.field_adm_number__ = 'Numéro d’adm.'
            self.field_for_adm_use__ = 'POUR UN USAGE ADMINISTRATIF UNIQUEMENT'
            self.field_fee_registration__ = 'Inscription'
            self.field_total_paid__ = 'Total payé'
            self.field_fee_paid__ = 'Frais payés'
            self.field_fee_balance__ = 'Balance'
            self.field_burser_sign__ = 'Signe du burseur'
            self.field_a_pdf_copy_of__ = 'Une copie pdf de'
            self.field_classform_gentd__ = 'des formulaires de classe ont été générés'
            self.field_classlt_gentd__ = 'la liste des classes a été générée'
            self.field_emp_list_for__ = 'LISTE DES EMPLOYÉS POUR LE'
            self.field_report_crd__ = 'BULLETIN'
            self.field_subject__ = 'Sujet'
            self.t_r_text = 'Un nouvel employé sera inscrit'
            self.registered_successfully_dlg_mssg = "Inscription réussie"
            self.register_new_series_btn_txt = "Enregistrer une nouvelle option"
            self.gen_reg_successflly = "a été enregistré avec succès"
            self.db_err_txt = "Erreur de base de données"
            self.user_cant_crt_bursr_acct = "Désolé, cet utilisateur n’arrive pas à créer un compte Bursar"
            self.a_new_subj__ = 'Un nouveau sujet: '
            self.wih_coef__ = 'avec coefficient: '
            self.task_asigned__ = 'Tâche assignée'
            self.will_be_add__ = 'seront ajoutés.'
            self.coef_err_mssg_txt = "Le coefficient doit être un entier"
            self.select_kls_txt_err = "Veuillez sélectionner un cours"
            self.swlect_gender = "Veuillez sélectionner le sexe"
            self.generate_emp_lst_massage = f"Générer une copie de la liste des employés"
            self.generate_as_pdf = 'Générer des pdf'
            self.generate_as_list_btn_txt = 'Genarate en tant que liste'
            self.generate_as_form_btn_txt = 'Générer en tant que formulaire'
            self.emp_lis_gentd = "Une copie pdf de la liste des employés a été générée"
            self.report_crd_gentd = "Une copie pdf des bulletins a été générée"
            self.select_tchr_subj_for_rst_txt = "Vous n’avez pas sélectionné d’enseignant ou de sujet pour ce résultat, faites-le avant de continuer"
            self.db_errr_rslttxt = "Erreur de base de données : veuillez vérifier que ce résultat n’existe pas déjà ou que les valeurs (marques) seq1 et seq2 sont toutes des nombres."
            self.seq1seq2_must_be_numbers = 'Les valeurs Seq1 et Seq2 ne prennent que des nombres'
        
            self.create_notesbtntxt = "Créer des notes"
            self.display_reg_stdttxt = "Inscrire un étudiant" 
            self.display_empl_listtxt = "Employés"
            self.gender = "Genre"
            self.export_registered_lbl_txt = "Exporter les étudiants inscrits"
        else:
            self.src_by_txt = 'search-by?'
            self.admin_connect_desription_mssg = "If the connection has been initialized from the main system, enter the code used and your user's password to create the connection"
            self.admin_code_txtfld_tx_box = "Code"
            self.admin_password_txtfld_tx_box = "Password"
            self.connect_btntxt = 'Connect'
            self.fail_pwd_or_code = "Your password or code is incorrect"
            self.fail_attmp_text_message = "fail attempts"
            self.all_fields_required_err = "All fields are required"
            self.write_notifi_lbl_txt = 'Write notification'
            self.value_type_body_lbl_txt = 'Body'
            self.choose_notifi_audience_btn_text = 'Choose Audience'
            self.sent_success_d_text = 'Sent'

            self.choose_notifi_status = 'Choose Status'
            self.remote_access_error_messg = 'Sorry! You have not enabled your school for remote access. To do this, go to Settings!'
            self.max_xter_error_mssg = 'Please check the Maximum number of characters required'
            self.fail_web_access = 'Failed! Please check if you have connections'
            self.remote_access_level_error_messg = 'Sorry! Your System operate at (level 1) which does not permit you to sent Notifications'
            self.display_notificatn_lst_ttle_text = 'Notifications'
            self.connection_fail_mssge = "Failed"
            self.connection_err_mssge = 'Error! Please check your Internet connection'
            self.field_archive__ = 'Archive'
            self.field_action_successful_ = 'Successful'
            self.invalid_skl_cntct_num_err_mssg = 'Please! Your Contact number seems to be invalid'
            self.database_err = "Database error"
            self.write_about_lbl_txt = 'Write About'
            self.note_photo_btn_txt = 'Photo'
            self.send_as_advertbtn_txt = 'send as school advert.. info..'
            self.shar_public_btn_txt = 'Share'
            self.public_data_lbl_text = "PUBLIC DATA"
            self.type_id_lbl_txt = "Type Teacher's tell or select 'Teacher' below"
            self.missing_file_err_mssg = "Error! Details: file missing"
            self.list_subj_cls_coef_lbl_txt = "Subject-Class's coefficients"
            self.fee_structure_lbl_txt = "School fee structure"
            self.display_craete_notes = "Create Notes"
            self.generate_time_table_lbl_txt = 'Generate teaching time table'

            self.cancle_btn_txxt = "CANCEL"
            self.save_task_btn_txt = "SAVE"
            self.continue_btn_tex = "CONTINUE"
            self.filed_close__ = 'CLOSE'
            self.unknwn_err = "Unknown error occured"
            self.field_failed__ = 'Failed'
            self.field_delete__ = 'Delete'
            self.field_deleted__ = 'Deleted Successfully'
            self.field_converted_successflly__ = "Converted Successfully"
            self.src_values = ['student id', 'Student name', 'class', 'Option']
            self.convertto_text = ['Convert to PDF file','Convert to Text file', 'Create CSV or Table data']
            self.note_fmt_text = ['Plain text', 'Table']
            self.menu_list_text  = ['Settings', "My Account"]

            self.registered_successflly = 'registered succesfully'
           
            self.email_field__ = "Email"
            self.tel_field__ = "Tel"
            self.contract_type_field_ = 'Contract type and description'
            self.field_function__ = 'Function'
            self.field_adm_form_for = "ADMISSION FORM FOR THE"
            self.field_class_list_for__ = 'CLASS LIST FOR'
            self.field_acdmc_yr = 'ACADEMIC YEAR'
            self.field_secndry_sectn_ = 'SECONDARY SECTION'
           
            self.field_term__ = 'Term'
            self.field_values__ = 'Values'
            self.field_pic_path__ = 'Picture path'
            self.field_date_of_adm__ = 'Date of admission'
            self.field_adm_number__ = 'adm. number'
            self.field_for_adm_use__ = 'FOR ADMINISTRATIVE USE ONLY'
            self.field_fee_registration__ = 'Registration'
            self.field_total_paid__ = 'Total Paid'
            self.field_fee_paid__ = 'Fees paid'
            self.field_fee_balance__ = 'Balance'
            self.field_burser_sign__ = 'Burser Sign'
            self.unknwn_err = "Unknown error occured"
            self.task_asigned__ = 'Task assigned'
            self.t_r_text = 'A new Employee will be registered'
            self.registered_successfully_dlg_mssg = "Registered Successfully"
            self.register_new_series_btn_txt = "Register new option"
            self.gen_reg_successflly = "was registered succesfully"
            self.db_err_txt = "Database error"
            self.user_cant_crt_bursr_acct = "Sorry this user can not create Bursar account"
            self.a_new_subj__ = 'A new subject: '
            self.wih_coef__ = 'with Coefficient: '
            self.will_be_add__ = 'will be added.'
            self.coef_err_mssg_txt = "The coefficient should be an integer"
            self.select_kls_txt_err = "Please Select a Class"
            self.swlect_gender = "Please Select gender"
            self.generate_emp_lst_massage = f"Generate a copy of employees' list"
            self.generate_as_pdf = 'Generate pdf'
            self.generate_as_list_btn_txt = 'Genarate as list'
            self.generate_as_form_btn_txt = 'Generate as Form'
            self.emp_lis_gentd = "A pdf copy of employees' list was generated"
            self.report_crd_gentd = "A pdf copy of report cards have been generated"
            self.select_tchr_subj_for_rst_txt = "You have not selected a teacher or a subject for this result, do so before you contunue"
            self.db_errr_rslttxt = "Database Error: please verify to be sure this results does not exists already or seq1 and seq2 values (marks) are all Numbers."
            self.seq1seq2_must_be_numbers = 'Seq1 and Seq2 values take only numbers'
            self.display_reg_stdttxt = "Register student"
            self.create_notesbtntxt = "Create Notes"
            self.display_empl_listtxt = "Employees"
            self.export_registered_lbl_txt = "Export Registered Students"

            self.gender = "Gender"
            if not int(self.is_admin_created):
                self.menu_list_text.append('Connect to school system')

     
            self.scr_a_copy = 'search student'

            self.ctable = "class" #table should be one of the class in school
            self.cschool = "School"

            ########
            self.font_size_list = ['tiny', 'small', 'medium', 'big', 'large']
            

    def reload_objects(self):

    

        #self.modal_view_obj = ModalView(auto_dismiss=False, padding=dp(3), anchor_y="center", size_hint=(.6, .4), background_color = [240/255, 235/255, 250/255, 1])
        self.modal_view_obj = ModalView(auto_dismiss=False, padding=dp(3), anchor_y="top", top=.1,  size_hint=(.8, .85))

        self.connect_school_box = MDBoxLayout(MDIconButton(id = '_clos_mdl_v_btn_id',icon = 'close', theme_icon_color = "Custom", icon_color = 'red',  pos_hint = {"center_y": .95, "center_x": .95}, on_release = self.dismiss_modal_view), 
                        MDLabel(text = self.admin_connect_desription_mssg, padding=(dp(5), dp(20), dp(5), dp(5)), pos_hint={"center_x": .5}, font_size='25sp', color='orange', adaptive_height = True,),
                        Item(id = '_admin_code_txtfld_id', hint_text = self.admin_code_txtfld_tx_box, max_text_length = 50, size_hint_x=(.5), pos_hint={"center_x": .5}, line_color_normal = "black", line_color_focus = 'green', hint_text_color_normal = 'orange', mode = "rectangle",),
                        Item(id = '_admin_password_txtfld_id', hint_text = self.admin_password_txtfld_tx_box, max_text_length = 50, size_hint_x=(.5), pos_hint={"center_x": .5}, line_color_normal = "black", line_color_focus = 'green', hint_text_color_normal = 'orange', mode = "rectangle", password=True),
                        MDRaisedButton(text= self.connect_btntxt, size_hint_x=(.6), pos_hint={"center_x": .5}, on_release = self.connect_admin_view),
                    orientation = 'vertical',
                    padding = "22dp",
                    spacing ="15dp",
                    adaptive_height = True,
                    
                    md_bg_color = 'white',
                )
        
  
        if self.language == 'Français':
            self.font_size_list = ["minuscule", "petite", "Douleur moyenne", "grande", "grandes"]
        else:
            self.font_size_list = ['tiny', 'small', 'medium', 'big', 'large']           
 
        ###############
        font_sizes = [
            {"viewclass": "OneLineListItem",
             "text": f"{size}",
             "height": dp(60),
             "on_release": lambda x=size: self.font_size_menu_callback(x),
             } for size in self.font_size_list
        ]
        self.font_size_menu = MDDropdownMenu(
            #background_color=self.theme_cls.primary_light,
            items=font_sizes,
            width_mult=4
        )

        ##########
        _search_fld_opt = [
            {"viewclass": "OneLineListItem",
              "text": s,
              "height": dp(40),
              "on_release": lambda x=s: self.set_query_(x),
             } for s in self.src_values
        ]

        self.search_field_view = MDDropdownMenu(
            items = _search_fld_opt,
            width_mult = 4,)

        ###############
        menu_viewcls = [
            {"viewclass": "OneLineListItem",
             "text": f"{fmt}",
             "height": dp(60),
             "width": dp(15),
             "on_release": lambda x=fmt: self.set_menu_callback(x),
             } for fmt in self.menu_list_text
        ]
        self.menu_header_obj = MDDropdownMenu(
            header_cls=MenuHeader(),
            #background_color=self.theme_cls.primary_light,
            items=menu_viewcls,
            width_mult=2
        )
    
    def show_search_field(self, button):
        self.search_field_view.caller = button
        self.search_field_view.open() 

    def set_query_(self, text):
        self.search_field_view.dismiss()
        self.src_by_txt = text

    def show_menu(self, button):
        self.menu_header_obj.caller = button
        self.menu_header_obj.open()

    def set_menu_callback(self, text):
        self.menu_header_obj.dismiss()
        self.progress_message2 = ''
      
        if (text == 'PARAMÈTRES') or (text == 'Settings'):
            #self.manager.current = 'settingsscrn'
            pass

        elif (text == "Teachers' site") or (text == "Site des enseignants"):
            pass
        elif (text == 'Connect to school system') or (text == "Se connecter au système scolaire"):
            self.ini_connect_school() 
    
        elif (text == "My Account") or (text == "Mon Compte"):
            #if self.account_name != '' and self.account_email != '':
            self.open_account_page()
    
    def instantiate_left_widget_lyouts(self):
    
        self.lbl_left_actn = MDBoxLayout(
                    MDFlatButton(id='_display_empl_list_btn_id', text=self.display_empl_listtxt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    MDFlatButton(id='_display_register_stdt_btn_id', text = self.display_reg_stdttxt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    #MDFlatButton(id='_display_series_btn_id', text = self.displayoptions, on_release=self.display_right),
                    MDFlatButton(id='_write_notes_btn_id', text = self.create_notesbtntxt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    MDFlatButton(id='_write_notification_btn_id', text = self.write_notifi_lbl_txt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    MDFlatButton(id='_fee_structure_btn_id', text = self.fee_structure_lbl_txt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    MDFlatButton(id='_export_stdts_btn_id', text = self.export_registered_lbl_txt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    #MDFlatButton(id='_remote_admins_btn_id', text = self.remote_admins_lbl_txt, on_release=self.display_right),
                    MDFlatButton(id='_generate_time_table_btn_id', text = self.generate_time_table_lbl_txt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                  
                    MDFlatButton(id='_write_about_btn_id', text = self.write_about_lbl_txt, theme_text_color = "Custom", text_color = 'blue', on_release=self.display_right),
                    
                
                    orientation='vertical',
                    adaptive_height = True,
            )
        
        self.display_left()

      

    def display_left(self, *args):
        self._left_tr_box.clear_widgets()
        self._left_tr_box.add_widget(self.lbl_left_actn)

    def display_right(self, obj):
        self.modal_view_obj.clear_widgets()
        try:
            #if (obj.id != '_add_subj_btn_id') and (obj.id != '_add_series_btn_id'):
            self._righ_tr_box.clear_widgets()
        except Exception:
            pass #self._righ_tr_box.clear_widgets()
        self._home_box_lyt.data = []
        self.is_busar = 0

        dte = datetime.now()
        if isinstance(obj, MDFlatButton) or isinstance(obj, MDIconButton):
            if obj.id == '_write_notification_btn_id':
                self.main_title_lbl_text = self.write_notifi_lbl_txt.upper()
                self.registr_std_lbl_text = ''
                self._home_box_lyt.data.append(
                    {
                        "viewclass": "WriteNotification",
                        "cid": str(self.admin_tel),
                        "tag": f"{dte.second}{dte.microsecond}_Tag",
                        "manager": self,
                        "callback": lambda x: x,
                    }
                )
            elif obj.id == '_display_empl_list_btn_id':
                self.show_class_list('emp')
                self.main_title_lbl_text = self.display_empl_lst_ttle_text.upper()
                self.registr_std_lbl_text = ''

            elif obj.id == '_remote_admins_btn_id':
                #self.list_remote_users_view()
                self.main_title_lbl_text = self.remote_admins_lbl_txt.upper()
                self.registr_std_lbl_text = ''

            elif obj.id == '_export_stdts_btn_id':
                #self.list_remote_users_view()
                self.main_title_lbl_text = self.export_registered_lbl_txt.upper()
                self.registr_std_lbl_text = ''  #
                self.in_export_students()
           
            elif obj.id == '_write_notes_btn_id':
                self.main_title_lbl_text = self.display_craete_notes.upper()
                self.registr_std_lbl_text = ''
                self._home_box_lyt.data.append(
                    {
                        "viewclass": "WriteNotes",
                        "tltl_hnt_t": "",
                        "tag": f"{dte.second}_Tag",
                        "manager": self,
                        "callback": lambda x: x,
                    }
                )

            elif obj.id == '_fee_structure_btn_id':
                self.main_title_lbl_text = self.fee_structure_lbl_txt.upper()
                self.registr_std_lbl_text = ''
                #self.display_fee_structure()
                #for i in range(8):
                self._home_box_lyt.data.append(
                {
                    "viewclass": "NotesList",
                    "id": str(1),
                    "tag": f"{dte.minute}{dte.second}_Tag",
                    "manager": self,
                    "callback": lambda x: x,
                }
            )


            elif obj.id == '_display_register_stdt_btn_id':
                self.registr_std_lbl_text = ''
                self.main_title_lbl_text = ''

                self._home_box_lyt.data.append(
                    {
                        "viewclass": "Register_Student",
                        "cschool": self.cschool,
                        'ctable': self.ctable,
                        "tag": f"{dte.minute}{dte.second}_Tag",
                        "manager": self,
                        "callback": lambda x: x,
                    }
                    )
        
            elif obj.id == '_generate_time_table_btn_id':
                self.registr_std_lbl_text = ''
                self.main_title_lbl_text = str(self.generate_time_table_lbl_txt).upper()
                #self.generate_time_table_view()
                #
           

            elif obj.id == '_display_task_btn_id':
                self.registr_std_lbl_text = ''
                self.main_title_lbl_text = self.list_of_task_lbl_txt_ttle.upper()
                #self.display_tasks()

            else:
                self.registr_std_lbl_text = ''
                self.main_title_lbl_text = ''
                #self._listbox.add_widget(self.screen_lble_box) 
                
        elif obj == '_search_student_btn_id':
            self.registr_std_lbl_text = ''
            self.main_title_lbl_text = ''
           
            #self._listbox.add_widget(self.list_student_lble_box)
            self.search_student_view(None, True)

        elif obj == '_cloud_btn_text':
            self.registr_std_lbl_text = ''
            self.main_title_lbl_text = self.public_data_lbl_text.upper()
            #self.get_public_data()

        else:
            self.registr_std_lbl_text = ''
            self.main_title_lbl_text = ''
            #self._listbox.add_widget(self.screen_lble_box) 

    def show_class_list(self, text):     
        database_ok = True
        using_employee = 0
        try:
            self.class_stdts_emp_list = self.db.querry_table_data('employee')
            self.using_employee = 1
            self.generated_list = 'emp list'

        except Exception:
            self.class_stdts_emp_list = []
            database_ok = False
        v = 0
        if database_ok:
            for student in self.class_stdts_emp_list: #self.session_data
                """try:
                    series = student[3] #Note this from employee class not student, just both are assign to one variable student = []
                    card2 = ClassList(
                    _text = f"{student[1]}",
                    s_text = str(student[0]),
                    t_text = series,
                    
                    ) #on_release = self.employee_details,
                    self._listbox.add_widget(card2)
                
                    self.messages_received = True
                except Exception:
                    pass"""

        else:
            self.gen_dialog_view(self.database_err)

    def ini_connect_school(self, *args):
        self.modal_view_obj.clear_widgets()
        self.modal_view_obj.add_widget(self.connect_school_box)
        self.modal_view_obj.open()

    def connect_admin_view(self, *args):
        self.admin_conn_code = (self.connect_school_box.ids._admin_code_txtfld_id.text).strip()
        self.admin_pwd = (self.connect_school_box.ids._admin_password_txtfld_id.text).strip()

        _url = f'http://127.0.0.1:8000/Accounts/details_adminuid/{self.admin_tel}/'
   
        if self.fail_attemps < 4:
            if self.admin_pwd == self.db.get_config_value('admin_user_pwd'):
                UrlRequest(
                    _url, 
                    timeout=120,
                    on_progress = self.connection_progress,
                    on_success = self.admin_connected_success,
                    on_error = self.error_connection,
                    req_headers = self.req_headers,
                    on_failure = self.student_list_failed,
                )
            else:
                self.fail_attemps += 1
                msg = f"{self.fail_attemps}/4 {self.fail_attmp_text_message}!"
                self.gen_dialog_view(f"{self.fail_pwd_or_code}\n\n {msg}")
                

    def admin_connected_success(self, r, *args):
        flag = True
        data = args[0]
        if self.language == 'Français':
            exists_msg = "L'administrateur existe déjà" 
            not_school_err = "Échec ! Quelque chose a mal tourné."
            created_msg = f"Vous êtes maintenant connecté en tant qu'administrateur renote à {self.schol_id}"
        else:
            exists_msg = "Admin exists already"
            not_school_err = "Failed! Something went wrong"
            created_msg = f"You are now connected as renote admin to {self.schol_id}"
       
        self.db.set_config('connecting_admin_user_pending', '1')
        try:
            admin_type = data['admin_type']
        except Exception:
            flag = False
       
        
        if flag:
            if data['code']:
                if self.admin_conn_code == data['code']:
                    if data['school'] == self.schol_id:
                        self.pending_admin_approval_id = int(data['id'])
                        
                        self.db.set_config('admin_user_conn_unique_id', str(data['id']))
                        self.db.set_config('admin_user_ac', data['code'])
                        self.db.set_config('admin_type', data['admin_type'])
                        self.db.set_config('admin_function_code', data["function_code"])
                        self.db.set_config('admin_function', data['function'])
                        self.db.set_config('admin_date_created', data['creaed_date'])

                        self.db.set_config('is_admin_connected', '1')

                        self.update_admin_create_server(data['id'])
                        self.connect_school_box.ids._admin_code_txtfld_id.text = ''
                        self.connect_school_box.ids._admin_password_txtfld_id.text = ''

                        self.modal_view_obj.dismiss()
                        self.gen_dialog_view(created_msg)
                    else:
                        self.gen_dialog_view(not_school_err)
                        print()
                else:
                    self.fail_attemps += 1
                    msg = f"{self.fail_attemps}/4 {self.fail_attmp_text_message}!"
                    self.gen_dialog_view(f"{self.fail_pwd_or_code}\n\n {msg}")
            else:
                self.gen_dialog_view(f"{exists_msg}")

    def update_admin_create_server(self, id):
        params = urllib.parse.urlencode({'code': '', 'created': 1})
        UrlRequest(
            f'http://127.0.0.1:8000/Accounts/update_admin/{id}/', 
            on_success = self.admin_server_update_success,
            req_body = params,
            req_headers = self.req_headers,
            on_error = self.error_connection,
            timeout=120,
            method = 'PATCH',
        )

    def admin_server_update_success(self, r, *args):
        self.db.set_config('has_updated_server', '1')
        self.db.set_config('connecting_admin_user_pending', '0')

    def dismiss_modal_view(self, *args):
        self.modal_view_obj.clear_widgets()
        self.modal_view_obj.dismiss()

    def listnotification_view(self, *args):
        self.use_saved_notification = False
        UrlRequest(
            f'http://127.0.0.1:8000/api/listnotificatn/', 
            on_success = self.list_notifications,
            req_headers = self.req_headers,
            on_error = self.error_connection,
            on_failure = self.list_notifications_fail,
            timeout=120,

        )

    def list_notifications_fail(self, r, *args):
        self.use_saved_notification = True

    def list_notifications(self, r, *args):
        database_ok = True
        data = args[0]
        """try:
            notifications = self.db.querry_table_data('notifications')
            prifile_pic = self.db.get_config_value('profile_pic')
        except Exception:
            database_ok = False"""

        def add_item(id, user, school, title, body, audience, status, date, ntype, photo = ""):
            print("id, user, school, title, body, audience, status, date, ntype, photo \n", id, user, school, title, body, audience, status, date, ntype, photo)
            
            self._home_box_lyt.data.append(
                    {
                        "viewclass": "NotificationClassList",
                        "id": str(id),
                        "user": user,
                        "school": school,
                        "title": title,
                        "body": body,
                        "audience": audience,
                        "status": status,
                        "date": date[:10],
                        "photo": photo,
                        "ntype": ntype,
                        "text": f"{title}",
                        "s_text": f"To {audience}",
                        "t_text": f"{ntype} Sent by {user}({school})",
                        "tag": f"{id}_Tag",
                        "manager": self,
                        "callback": lambda x: x,
                    }
                )#self.notification_set_view
          
        self._home_box_lyt.data = []

        if self.language == 'Français':
            to_lbl = 'à'
        else:
            to_lbl = 'to'
        pic = self.resourse_path("assets/images/appicon.png")
        
        for n in data['results']:
            add_item(str(n["id"]), n["user_id"], n["school_id"], n["notification_title"], n["notification_body"], n["audience"],  n["status"], n["date"], "notification", pic)

        """if database_ok:
            if len(notifications) != 0:
                for n in notifications: #self.session_data
                    if int(n[7]):
                        avail = 'Public'
                    else:
                        avail = 'Archived'
                    
                    try:
                        add_item(f"{str(n[0])}", f"{str(n[3])}", f"{str(n[6])} {to_lbl} {str(n[5])}", f"{avail}",  f"{str(n[4])}", prifile_pic)
                        
                    except Exception:
                        pass
            else:
                self.gen_dialog_view(self.no_data_found_lbl_text)
     
        else:
            self.gen_dialog_view(self.database_err)
            self.play_fail_sound()"""
        

    def error_connection_view(self, r, *args):
        print("error: ", args)
        self.gen_dialog_view(self.connection_err_mssge)

    
    def connection_failure_view(self, r, *args):
        print("fail: ", args)
        self.gen_dialog_view(self.connection_fail_mssge)


    def display_csv_data_from_file(self, *args):
        self.read_csv_file()

    def read_csv_file(self, *args):
        if self.fourbtn_gen_dialg:
            self.fourbtn_gen_dialg.dismiss()
        
        if self.language == 'Français':
            txt = "Veuillez choisir uniquement un fichier csv"
        else:
            txt = "Please choose but a csv file"
        if os.path.exists(self.file):
            if self.fileextension == ".csv":
                with open(f'{self.file}', 'r') as csvfn:
                    self.csv_reader = csv.reader(csvfn)
                    l = []
                    ff = []
                    index = 0
                    for line in self.csv_reader:
                        if len(line) > 1:
                            for f in line:
                                ff.append(f)
                            self.csv_list_field.append(ff) #tuple([f, dp(30)])
                            ff = []
                        break
                    for line in self.csv_reader:
                        if len(line) > 1:
                        
                            for field in line:
                                l.append(field)

                            self.csv_list_data.append(l)
                            l = []
                    #del self.csv_list_data[0] 
                #print("self.csv_reader: ", self.csv_reader)  
                
                #print("self.csv_list_field: ", self.csv_list_field, "self.csv_list_data: ", self.csv_list_data)  
                
                self.view_table()
            else:
                toast(txt)
        else:
            self.gen_dialog_view(self.missing_file_err_mssg)

    def list_csv_notes_callbackk(self, *args):
        pass


    def get_admin_user_name(self):
        try:
            return os.getlogin()
        except Exception:
            return None
        
  
    def view_table(self):

        error_line = []
        _fields_ok = True
        text = ''

        def add_item(id, text):
            
            self._home_box_lyt.data.append(
                    {
                        "viewclass": "OneLineListClassList",
                        "id": str(id),
                        "_text": text,
                        "tag": f"{id}_Tag",
                        "manager": self,
                        "callback": lambda x: x,
                    }
                )#self.notification_set_view
          
        self._home_box_lyt.data = []
    
        self.read_from_edit_sect = False
        if self.read_from_edit_sect:
            pass
        else:
            if len(self.csv_list_data) != 0:
                for f in self.csv_list_field:
                    try:
                        #if self.marksheet_from_web_view:
                        #    text += f"{f[0]}   {f[1]}       {f[2]}        {f[3]}"
                        
                        #else:
                        add_item(str(f[0]), f"{f[0]}   {f[1]}       {f[2]}        {f[3]}")
                     
                    except Exception:
                        _fields_ok = False
                if _fields_ok:   
                    for r in self.csv_list_data: #self.session_data
                        try:
                            #if self.marksheet_from_web_view:
                            #    text += f"{f[0]}   {f[1]}       {f[2]}        {f[3]}"
                            #else:
                            add_item(str(r[0]), f"{r[0]}            {r[1]}           {r[2]}           {r[3]}")
                            
                        except Exception:
                            error_line.append(r)
                else:
                    self.gen_dialog_view(f'{self.invalid_csv_fielf_list_err_mssgs}')
                    
            else:
                self.gen_dialog_view(self.no_data_found_lbl_text)
              
            #    self.update_note()
            self.insert_from_csv = True

            if len(error_line) != 0:
                self.gen_dialog_view(f'{self.invalid_csv_line_list_err_mssgs} : \n\n {error_line}')
       
    def open_account_page(self, *args):
        pass

    def font_size_callback(self, button):
        self.font_size_menu.caller = button
        self.font_size_menu.open()

    def font_size_menu_callback(self, text_item):
        if self.font_size_menu:
            self.font_size_menu.dismiss()
        if text_item == "tiny" or text_item == "minuscule":
            self.tchar_font_size = "9sp"
            self.bchar_font_size = "7sp"
        if text_item == "small" or text_item == "petite":
            self.tchar_font_size = "14sp"
            self.bchar_font_size = "11sp"
        elif text_item == "medium" or text_item == "Douleur moyenne":
            self.tchar_font_size = "23sp"
            self.bchar_font_size = "18sp"
        elif text_item == "big" or text_item == "grande":
            self.tchar_font_size = "28sp"
            self.bchar_font_size = "23sp"
        elif text_item == "large" or text_item == "grandes":
            self.tchar_font_size = "35sp"
            self.bchar_font_size = "30sp"
        #self.db.set_config('current_font_size', text_item)
        #self.db.set_config('current_font_size_value', self.bchar_font_size)

 
    def note_formt_menu_callback(self, text):
        self.ntype = text

    def show_more_actions(self, *args):
        print("Show more actions")

    
    def play_succ_sound(self):
        #try:
        if self.success_sound:
            self.success_sound.volume = self.current_volume_slider_value
            self.success_sound.play()
        #except Exception:
        #    pass

    def play_fail_sound(self):
        if self.failure_sound:
            #try:
            self.failure_sound.volume = self.current_volume_slider_value
            self.failure_sound.play()
            #except Exception:
            #    pass

    def play_requ_sonud(self):

        if self.req_sound:
            self.req_sound.volume = self.current_volume_slider_value
            self.req_sound.play()
        #except Exception:
        #    pass

    def in_export_students(self, *args):
        if self.language == 'Français':
            _mssgs = "Vous pouvez effectuer une exportation locale pour déplacer tous les étudiants inscrits ici vers un fichier csv qui sera enregistré dans le répertoire des documents ou une exportation à distance pour envoyer au système principal pour une inscription automatique."
            btn1_msg = "Exportation locale"
            btn2_msg = "Exportation à distance"

            decl_msg = "Fermer"
        else:
            _mssgs = "You can take local export to move all the students registered here to a csv file which will be saved in the document directory or remote export to send to the main system for automatic registering"
            btn1_msg = "Local export"
            btn2_msg = "Remote export"

            decl_msg = "Close"

        self.three_buttons_general_dailog(decl_msg, btn1_msg, btn2_msg, _mssgs, self.export_student_view_local, self.export_student_view_remote)
  
    def export_student_view_local(self, *args):
        try:
            self.three_gen_dialg.dismiss()
        except Exception:
            pass

        students = self.db.querry_data_all("csvstudents", '*')
        studentcsvcount = int(self.db.get_config_value("studentcsvcount"))
        fields = ["first_name", "last_name", "health_situation", "sex", "date_of_birth", "place_of_birth", "father_name", "father_occupation", "mother_name", "mother_occupation", "father_contact", "mother_contact", "is_transfer_case", "reason_for_transfer", "klass", "student_series", "date_of_adm", "fees_paid", "is_fee_completed", "Residents", "other_infor"]
  
        if self.get_admin_user_name() != None:
            self.directory = self.resourse_path(f"C:\\Users/{self.get_admin_user_name()}/Documents/SM Admin/StudentsCSV/")
        else:
            self.directory = self.resourse_path(f"{pathlib.Path.home() / 'Ducuments'}/SM Admin/StudentsCSV/")

        if not os.path.exists(self.directory):
            os.makedirs(self.directory)
        studentcsvcount = studentcsvcount + 1

        self.filename = f"csvstudents{studentcsvcount}.csv"
        self.file_path = os.path.join(self.directory, self.filename)

        if self.language == 'Français':
            successtxt = f"students exported successfully\n\n Path: {self.file_path}"
            errortxt = f"An unknown error occured while extracting students"
            
        else:
            successtxt = f"students exported successfully\n\n Path: {self.file_path}"
            errortxt = f"An unknown error occured while extracting students"

        try:
            with open(self.file_path, 'w') as csvfile:
                csvwriter = csv.writer(csvfile)
                csvwriter.writerow(fields)
                for s in students:
                    csvwriter.writerow([s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[8], s[9], s[10], s[11], s[12], str(s[13]), s[14], s[15], s[16], s[17], str(s[18]), str(s[19]), s[20], s[12]])
            self.gen_dialog_view(successtxt)
            self.db.set_config("studentcsvcount", str(studentcsvcount))
            self.db.delete_all_table_data("csvstudents")
        except Exception:
            self.gen_dialog_view(errortxt)    

    def export_student_view_remote(self, *args):
        try:
            self.three_gen_dialg.dismiss()
        except Exception:
            pass
        if self.language == 'Français':
            con_err_msg = "Vous n'êtes actuellement connecté à aucun système scolaire."
        else:
            con_err_msg = "You are not currently connected to any school system"
        try:
            self.three_gen_dialg.dismiss()
        except Exception:
            pass
        remote_user_connected = False

        if remote_user_connected:
            self.gen_dialog_view("Cannot export students remotely")
        else:
            self.gen_dialog_view(con_err_msg)


    def reload_web_data(self, *args):
        student_list_url = f'http://127.0.0.1:8000/Accounts/studentlistcreate/?school_id={self.schol_id}'
        teacher_task_list_url = f'http://127.0.0.1:8000/Accounts/emplschclssubjlistcreate/?school_id={self.schol_id}'
        fee_structure_list_url = f'http://127.0.0.1:8000/api/feebulklistcreate/?school={self.schol_id}'

        UrlRequest(
            student_list_url, 
            timeout=120,
            on_progress = self.connection_progress,
            on_success = self.student_list_success,
            on_error = self.error_connection,
            req_headers = self.req_headers,
            on_failure = self.student_list_failed,
        )

        UrlRequest(
            teacher_task_list_url, 
            timeout=120,
            on_progress = self.connection_progress,
            on_success = self.teacher_task_list_success,
            on_error = self.error_connection,
            req_headers = self.req_headers,
            on_failure = self.teacher_task_list_failed,
        )

        UrlRequest(
            fee_structure_list_url, 
            timeout=120,
            on_success = self.fee_structure_list_success,
            req_headers = self.req_headers,
           
        )

    def fee_structure_list_success(self, r, *args):
        self.db.delete_all_table_data('fee_structure')
        flag = True
        datas = (list(args))[0]
        
        try:
            if len(datas['results']) == 0:
                flag = False
        except Exception:
            flag = False
            print("Load students error")

        if flag:
            for data in datas['results']:
                print(data)
                fields_str = 'id, school_id, klass_id, registration_fee, school_fees, fee_description, lastly_updated_date'
                values_str = f"'{data['id']}', '{data['school']}', '{data['klass_id']}', {data['registration_fee']}, {data['school_fees']}, '{data['fee_description']}', '{data['lastly_updated_date']}'"
                #try:
                self.db.insert_into_table('fee_structure', fields_str, values_str)
                #except Exception:
                #    pass

    def teacher_task_list_success(self, r, *args):
        self.db.delete_all_table_data('TchrSkulKlassSubj')
        flag = True
        datas = (list(args))[0]
        
        try:
            if len(datas['results']) == 0:
                flag = False
        except Exception:
            flag = False
            print("tchr class subj load erro")

        if flag:
            for data in datas['results']:
                
                fields_str = 'id, emp_id, emp_name, deptmt_id, klass_id, subj_id'
                values_str = f"'{data['id']}', '{data['emp_id']}', '{data['emp_name']}', '{data['school_id']}', '{data['klass_id']}', '{data['subject_id']}'"
                #try:
                self.db.insert_into_table('TchrSkulKlassSubj', fields_str, values_str)
                #except Exception:
                #    pass

    def teacher_task_list_failed(self, r, *args):
        print(r, args)

    def student_list_success(self, r, *args):
        self.db.delete_all_table_data('students')
        flag = True
        datas = (list(args))[0]
        
        try:
            if len(datas['results']) == 0:
                flag = False
        except Exception:
            flag = False
            print("Load students error")

        if flag:
            for data in datas['results']:
                print(data)
                fields_str = 'id, student_id, first_name, last_name, sex, date_of_birth, place_of_birth, father_name, father_contact, mother_name, mother_contact, klass, student_series, date_of_adm, fees_paid, is_fee_completed, fees_owed, residence, admission_number, blacklisted'
                values_str = f"'{data['id']}', '{data['student_id']}', '{data['first_name']}', '{data['last_name']}', '{data['sex']}', '{data['date_of_birth']}', '{data['place_of_birth']}', '{data['father_name']}', '{data['father_contact']}', '{data['mother_name']}', '{data['mother_contact']}', '{data['klass']}', '{data['student_series']}', '{data['date_of_adm']}', '{data['fees_paid']}', {data['is_fee_completed']}, '{data['fees_owed']}', '{data['residence']}', '{(data['admission_number'])}', '{int(data['blacklisted'])}'"
                #try:
                self.db.insert_into_table('students', fields_str, values_str)
                #except Exception:
                #    pass
      
    def connection_progress(self, r,*args):
        self.progressx_text_msg = ""

    def student_list_failed(self, r, *args):
        print(r, args)

    

    def search_student_view(self, src_text, search = False):
        def add_item(id, student_id, f_name, l_name, student_series, photo):
            
            self._home_box_lyt.data.append(
                    {
                        "viewclass": "StudentClassView",
                        "id": str(id),
                        "student_id": student_id,
                        "f_name": f_name,
                        "l_name": l_name,
                        "student_series": student_series,
                        "photo": photo,
                        "tag": f"{id}_Tag",
                        "manager": self,
                        "callback": lambda x: x,
                    }
                )
          
        self._home_box_lyt.data = []

        count = 0
        if search and ((src_text).strip() != '')  and (self.src_by_txt is not None):
            if (self.src_by_txt != 'search-by?') and (self.src_by_txt != 'recherché par?'):
                if (self.src_by_txt == 'student id') or (self.src_by_txt == 'student id'):
                    for std in self.student_list:
                        #if std[15] == 
                        if ((src_text).strip()).lower() in std[1]:
                            if std[5] == 'male' or std[5] == 'homme':
                                photo = "./assets./images/male_d_photo.jpg"
                            else:
                                photo = "./assets./images/female_d_photo.jpg"
                            """if str(std[20]) == '1':
                                is_fee_completed = 'Yes'
                            else:
                                is_fee_completed = 'No'

                            if str(std[25]) == '1':
                                blacklisted = 'Yes'
                            else:
                                blacklisted = 'No'"""
                            add_item(std[0], std[1], std[2], std[3], std[17], photo)
                            count += 1
                elif (self.src_by_txt == 'Student name') or (self.src_by_txt == 'Nom'):
                    for std in self.student_list:
                        if ((((src_text).strip()).lower()) in (std[2]).lower()) or (((src_text).strip()).lower() in (std[3]).lower()):
                            if std[5] == 'male' or std[5] == 'homme':
                                photo = "./assets./images/male_d_photo.jpg"
                            else:
                                photo = "./assets./images/female_d_photo.jpg"
                            """if str(std[20]) == '1':
                                is_fee_completed = 'Yes'
                            else:
                                is_fee_completed = 'No'

                            if str(std[25]) == '1':
                                blacklisted = 'Yes'
                            else:
                                blacklisted = 'No'"""
                            add_item(std[0], std[1], std[2], std[3], std[17], photo)
                            count += 1
                elif (self.src_by_txt == 'class') or (self.src_by_txt == 'classe'):
                    for std in self.student_list:
                        if (((src_text).strip()).lower()) in (std[16]).lower():
                            if std[5] == 'male' or std[5] == 'homme':
                                photo = "./assets./images/male_d_photo.jpg"
                            else:
                                photo = "./assets./images/female_d_photo.jpg"
                            """if str(std[20]) == '1':
                                is_fee_completed = 'Yes'
                            else:
                                is_fee_completed = 'No'

                            if str(std[25]) == '1':
                                blacklisted = 'Yes'
                            else:
                                blacklisted = 'No'"""
                            add_item(std[0], std[1], std[2], std[3], std[17], photo)
                            count += 1
                elif (self.src_by_txt == 'Option') or (self.src_by_txt == 'Série d’étudiants'):
                    for std in self.student_list:
                        if (((src_text).strip()).lower()) in (std[17]).lower():
                            if std[5] == 'male' or std[5] == 'homme':
                                photo = "./assets./images/male_d_photo.jpg"
                            else:
                                photo = "./assets./images/female_d_photo.jpg"
                            """if str(std[20]) == '1':
                                is_fee_completed = 'Yes'
                            else:
                                is_fee_completed = 'No'

                            if str(std[25]) == '1':
                                blacklisted = 'Yes'
                            else:
                                blacklisted = 'No'"""
                            add_item(std[0], std[1], std[2], std[3], std[17], photo)
                            count += 1
            else:
                
                for std in self.student_list:
                    if ((src_text).strip()).lower() in std[1]:
                        
                        if std[4] == 'male' or std[4] == 'homme':
                            photo = "./assets./images/male_d_photo.jpg"
                        else:
                            photo = "./assets./images/female_d_photo.jpg"
                        """if str(std[20]) == '1':
                            is_fee_completed = 'Yes'
                        else:
                            is_fee_completed = 'No'

                        if str(std[25]) == '1':
                            blacklisted = 'Yes'
                        else:
                            blacklisted = 'No'"""
                        add_item(std[0], std[1], std[2], std[3], std[17], photo)
                        count += 1
        else:
            for std in self.student_list:
                if ((src_text).strip()).lower() in std[1]:
                    if std[5] == 'male' or std[5] == 'homme':
                        photo = "./assets./images/male_d_photo.jpg"
                    else:
                        photo = "./assets./images/female_d_photo.jpg"
                    """if str(std[20]) == '1':
                        is_fee_completed = 'Yes'
                    else:
                        is_fee_completed = 'No'

                    if str(std[25]) == '1':
                        blacklisted = 'Yes'
                    else:
                        blacklisted = 'No'"""
                    add_item(std[0], std[1], std[2], std[3], std[17], photo)
                    count += 1
                
        if self.language == 'Français':
            self.scr_a_copy = f"recherche. count: {count}"

        else:
            self.scr_a_copy = f"search a Student. count: {count}"

    def is_valid_student_id(self, student_id):
        pattrn = r'^\d{4}[A-Za-z]\d*$'
        return re.fullmatch(pattrn, student_id) is not None
    
    def search_student_web(self, *args):

        if (self._search_stdt.text).strip() != "":
            if self.is_valid_student_id(self._search_stdt.text):
                logout_url = f'http://127.0.0.1:8000/Accounts/detailsStudent/{self._search_stdt.text}/'
                
                UrlRequest(
                    logout_url, 
                    timeout=120,
                    on_progress = self.search_student_web_progress,
                    on_success = self.search_student_web_success,
                    on_error = self.error_connection,
                    req_headers = self.req_headers,
                    
                    on_failure = self.search_student_web_failure,
                )

    def search_student_web_progress(self, r, *args):
        print("searching")

    def search_student_web_failure(self, r, *args):
        print("Student not found")

    def search_student_web_success(self, r, *args):
        datas = (list(args))[0]
        try:
            if len(datas['results']) == 0:
                flag = False
        except Exception:
            flag = False

    def display_home_view(self, *args):
        print("open home ")

    def gen_dialog_view(self, mssge):
        self.gen_dialog = None
        if self.gen_dialog is None:
            self.gen_dialog = MDDialog(
                text = mssge,
                radius = [20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = 'OK',
                        theme_text_color='Custom',
                        on_release = self.closegendialog,
                    ),
                ]
            )
            self.gen_dialog.open()

    def closegendialog(self, *args):
        if self.gen_dialog is not None:
            self.gen_dialog.dismiss()


    def two_buttons_general_dailog(self, accept_mssge, decline_mssg, label_text_mssg, callback):
   
        self.twobuttn_dialog = None
        if self.twobuttn_dialog is None:
            self.twobuttn_dialog = MDDialog(
                text = label_text_mssg,
                radius = [20, 7, 20, 7],
                buttons = [
                    MDFlatButton(
                        text = decline_mssg,
                        theme_text_color='Custom',
                       on_release = self.closetwobuttndialog,
                    ),

                    MDFlatButton(
                        text = accept_mssge,
                        theme_text_color='Custom',
                        on_release = callback,
                    ),
                ]
            )
            self.twobuttn_dialog.open()

    def closetwobuttndialog(self,*args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass 

    def four_buttons_general_dailog(self, decline_text, action1_text, action2_text, action3_text, lable_mssg, action1_callback, action2_callback, action3_callback):
        
        self.fourbtn_gen_dialg = None
        if self.fourbtn_gen_dialg is None:
            self.fourbtn_gen_dialg = MDDialog(
                text = lable_mssg,
                radius = [20, 7, 20, 7], 
                buttons = [
                    MDFlatButton(
                        text = decline_text,
                        theme_text_color='Custom',
                       on_release = self.closethreebuttndialog,
                    ),

                    MDFlatButton(
                        text = action1_text,
                        theme_text_color='Custom',
                        on_release = action1_callback,
                    ),
                    MDFlatButton(
                        text = action2_text,
                        theme_text_color='Custom',
                        on_release = action2_callback,
                    ),
                    MDFlatButton(
                        text = action3_text,
                        theme_text_color='Custom',
                        on_release = action3_callback,
                    ),
                ]
            )
            self.fourbtn_gen_dialg.open()

    def closethreebuttndialog(self,*args):
        try:
            self.fourbtn_gen_dialg.dismiss()
        except Exception:
            pass

    def three_buttons_general_dailog(self, decline_text, action1_text, action2_text, lable_mssg, action1_callback, action2_callback):
        
        self.three_gen_dialg = None
        if self.three_gen_dialg is None:
            self.three_gen_dialg = MDDialog(
                text = lable_mssg,
                radius = [20, 7, 20, 7], 
                buttons = [
                    MDFlatButton(
                        text = decline_text,
                        theme_text_color='Custom',
                       on_release = self.closethreebuttndialog,
                    ),

                    MDFlatButton(
                        text = action1_text,
                        theme_text_color='Custom',
                        on_release = action1_callback,
                    ),
                    MDFlatButton(
                        text = action2_text,
                        theme_text_color='Custom',
                        on_release = action2_callback,
                    ),
             
                ]
            )
            self.three_gen_dialg.open()

    def closethreebuttndialog(self,*args):
        try:
            self.three_gen_dialg.dismiss()
        except Exception:
            pass

    def inilogout(self, *args):
        if self.language == 'Français':
             mssge = ''
             yesbtn = ''
             closebtn = ''
        else:
            mssge = 'Do you want to logout?'
            yesbtn = 'Yes logout'
            closebtn = 'Close'

        self.two_buttons_general_dailog(yesbtn,closebtn,mssge, self.logout)
      
    def logout(self, *args):
        try:
            self.twobuttn_dialog.dismiss()
        except Exception:
            pass
        logout_url = 'http://127.0.0.1:8000/Accounts/logout/'
        auth_data = urllib.parse.urlencode({'refresh': self.ref_token})
        
        UrlRequest(
            logout_url, 
            timeout=120,
            on_progress = self.connection_progress,
            on_success = self.logout_success,
            on_error = self.error_connection,
            req_headers = self.req_headers,
            req_body = auth_data,
            on_failure = self.logout_success,
        )

    def logout_success(self, result, *args):
        self.db.set_config('ref', '')
        self.db.set_config('acc', '')
        self.manager.current = 'initial_store'

    def error_connection(self, result, *args):
        pass

    def failed_connection(self, result, *args):
        pass

    @staticmethod
    def resourse_path(relative_path):
        #return an absolute path
        try:
            base_path = sys._MEIPASS
        except Exception:
            #derive the absolute path of the relative_path
            base_path = os.path.abspath('.')

        return os.path.join(base_path, relative_path)

    Builder.load_string(home_kv_string)
            
    




class SMAdminApp(MDApp):

    def on_pause(self, *args):
        return True
    
    def start_app(self):
        self.dont_gc = None

        
    def build(self):
   
        self.sm = MDScreenManager()#transition=MDFadeSlideTransition()

        #if self.config.get('store', 'initialize') == str(0):
        self.sm.add_widget(InitialWindow(name="initial_store")) 
        self.sm.add_widget(HomeWindow(name="home_screen"))

        return self.sm #NB if you dont return the screen instance, only
                        #blank screen will be displace

if __name__=="__main__":
    SMAdminApp().run()
