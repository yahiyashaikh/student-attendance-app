# ==========================================
# STUDENT ATTENDANCE APP
# MOBILE FRIENDLY VERSION
# ==========================================

from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.dialog import MDDialog
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.card import MDCard

from kivy.uix.gridlayout import GridLayout

from datetime import datetime

import sqlite3
import csv


# ==========================================
# DATABASE
# ==========================================

conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attendance_date TEXT,
    subject TEXT,
    roll_no TEXT,
    name TEXT,
    attendance TEXT
)
""")

conn.commit()


# ==========================================
# LOGIN SCREEN
# ==========================================

# ==========================================
# LOGIN SCREEN
# ==========================================

class LoginScreen(MDScreen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # MAIN LAYOUT
        main_layout = MDBoxLayout(
            orientation="vertical",
            padding=20
        )

        # CENTER CONTAINER
        center_layout = MDBoxLayout(
            orientation="vertical",
            spacing=20,
            size_hint=(1, None),
            height=350,
            pos_hint={"center_y": 0.5}
        )

        # TITLE
        title = MDLabel(
            text="Student Attendance App",
            halign="center",
            font_style="H4",
            size_hint_y=None,
            height=80
        )

        # USERNAME
        self.username = MDTextField(
            hint_text="Username",
            mode="rectangle"
        )

        # PASSWORD
        self.password = MDTextField(
            hint_text="Password",
            password=True,
            mode="rectangle"
        )

        # LOGIN BUTTON
        login_btn = MDRaisedButton(
            text="LOGIN",
            pos_hint={"center_x": 0.5},
            size_hint=(0.7, None),
            height=50
        )

        login_btn.bind(on_release=self.login)

        # ADD TO CENTER LAYOUT
        center_layout.add_widget(title)

        center_layout.add_widget(self.username)

        center_layout.add_widget(self.password)

        center_layout.add_widget(login_btn)

        # ADD TO MAIN
        main_layout.add_widget(center_layout)

        self.add_widget(main_layout)

    # LOGIN FUNCTION
    def login(self, instance):

        if (
            self.username.text == "admin"
            and
            self.password.text == "1234"
        ):

            self.manager.current = "attendance"

        else:

            dialog = MDDialog(
                title="Error",
                text="Invalid Login"
            )

            dialog.open()

# ==========================================
# HISTORY SCREEN
# ==========================================

class HistoryScreen(MDScreen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = MDBoxLayout(
            orientation="vertical",
            spacing=10,
            padding=10
        )

        title = MDLabel(
            text="Attendance History",
            halign="center",
            font_style="H4",
            size_hint_y=None,
            height=50
        )

        layout.add_widget(title)

        scroll = MDScrollView()

        self.history_layout = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None,
            padding=10
        )

        self.history_layout.bind(
            minimum_height=
            self.history_layout.setter("height")
        )

        scroll.add_widget(self.history_layout)

        layout.add_widget(scroll)

        back_btn = MDRaisedButton(
            text="Back",
            size_hint=(0.5, None),
            height=50,
            pos_hint={"center_x": 0.5}
        )

        back_btn.bind(on_release=self.go_back)

        layout.add_widget(back_btn)

        self.add_widget(layout)

    def load_history(self):

        self.history_layout.clear_widgets()

        cursor.execute("""
        SELECT attendance_date,
               subject,
               roll_no,
               name,
               attendance
        FROM attendance
        ORDER BY id DESC
        """)

        records = cursor.fetchall()

        for record in records:

            card = MDCard(
                orientation="vertical",
                padding=15,
                spacing=10,
                size_hint=(1, None),
                height=180,
                radius=[20]
            )

            card.add_widget(
                MDLabel(
                    text=f"Date: {record[0]}"
                )
            )

            card.add_widget(
                MDLabel(
                    text=f"Subject: {record[1]}"
                )
            )

            card.add_widget(
                MDLabel(
                    text=f"Roll No: {record[2]}"
                )
            )

            card.add_widget(
                MDLabel(
                    text=f"Name: {record[3]}"
                )
            )

            card.add_widget(
                MDLabel(
                    text=f"Attendance: {record[4]}"
                )
            )

            self.history_layout.add_widget(card)

    def go_back(self, instance):

        self.manager.current = "attendance"


# ==========================================
# DASHBOARD SCREEN
# ==========================================

class DashboardScreen(MDScreen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = MDBoxLayout(
            orientation="vertical",
            spacing=10,
            padding=10
        )

        title = MDLabel(
            text="Dashboard",
            halign="center",
            font_style="H4",
            size_hint_y=None,
            height=50
        )

        layout.add_widget(title)

        scroll = MDScrollView()

        self.card_layout = GridLayout(
            cols=1,
            spacing=10,
            size_hint_y=None,
            padding=10
        )

        self.card_layout.bind(
            minimum_height=
            self.card_layout.setter("height")
        )

        scroll.add_widget(self.card_layout)

        layout.add_widget(scroll)

        back_btn = MDRaisedButton(
            text="Back",
            size_hint=(0.5, None),
            height=50,
            pos_hint={"center_x": 0.5}
        )

        back_btn.bind(on_release=self.go_back)

        layout.add_widget(back_btn)

        self.add_widget(layout)

    def load_dashboard(self):

        self.card_layout.clear_widgets()

        cursor.execute("""
        SELECT COUNT(DISTINCT roll_no)
        FROM attendance
        """)

        total_students = cursor.fetchone()[0]

        cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE attendance='Present'
        """)

        present_count = cursor.fetchone()[0]

        cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE attendance='Absent'
        """)

        absent_count = cursor.fetchone()[0]

        cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        """)

        total_records = cursor.fetchone()[0]

        percentage = 0

        if total_records > 0:

            percentage = (
                present_count / total_records
            ) * 100

        data = [

            ("Total Students",
             str(total_students)),

            ("Present Records",
             str(present_count)),

            ("Absent Records",
             str(absent_count)),

            ("Overall %",
             f"{percentage:.2f}%")
        ]

        for title, value in data:

            card = MDCard(
                orientation="vertical",
                padding=20,
                spacing=10,
                size_hint=(1, None),
                height=130,
                radius=[20]
            )

            card.add_widget(
                MDLabel(
                    text=title,
                    halign="center"
                )
            )

            card.add_widget(
                MDLabel(
                    text=value,
                    halign="center",
                    font_style="H4"
                )
            )

            self.card_layout.add_widget(card)

    def go_back(self, instance):

        self.manager.current = "attendance"


# ==========================================
# ATTENDANCE SCREEN
# ==========================================

class AttendanceScreen(MDScreen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.students = []

        main_layout = MDBoxLayout(
            orientation="vertical",
            spacing=10,
            padding=10
        )

        # TITLE
        title = MDLabel(
            text="Student Attendance",
            halign="center",
            font_style="H4",
            size_hint_y=None,
            height=50
        )

        main_layout.add_widget(title)

        # DATE
        self.current_date = (
            datetime.now()
            .strftime("%d-%m-%Y")
        )

        date_label = MDLabel(
            text=f"Date: {self.current_date}",
            halign="center",
            size_hint_y=None,
            height=40
        )

        main_layout.add_widget(date_label)

        # SUBJECT
        subject_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=10,
            size_hint_y=None,
            height=60
        )

        self.subject_input = MDTextField(
            hint_text="Subject",
            mode="rectangle",
            readonly=True
        )

        self.subject_input.text = "Python"

        subject_btn = MDRaisedButton(
            text="Subject"
        )

        subject_btn.bind(
            on_release=self.open_subject_menu
        )

        subject_layout.add_widget(
            self.subject_input
        )

        subject_layout.add_widget(subject_btn)

        main_layout.add_widget(subject_layout)

        # INPUT
        self.roll_input = MDTextField(
            hint_text="Roll No",
            mode="rectangle"
        )

        self.name_input = MDTextField(
            hint_text="Student Name",
            mode="rectangle"
        )

        add_btn = MDRaisedButton(
            text="Add Student",
            size_hint=(1, None),
            height=50
        )

        add_btn.bind(on_release=self.add_student)

        main_layout.add_widget(self.roll_input)
        main_layout.add_widget(self.name_input)
        main_layout.add_widget(add_btn)

        # SEARCH
        self.search_input = MDTextField(
            hint_text="Search Student",
            mode="rectangle"
        )

        self.search_input.bind(
            text=self.search_student
        )

        main_layout.add_widget(self.search_input)

        # SCROLL
        scroll = MDScrollView()

        self.student_layout = GridLayout(
            cols=1,
            spacing=15,
            size_hint_y=None,
            padding=10
        )

        self.student_layout.bind(
            minimum_height=
            self.student_layout.setter("height")
        )

        scroll.add_widget(self.student_layout)

        main_layout.add_widget(scroll)

        # SUMMARY
        self.total_label = MDLabel(
            text="Total Students: 0",
            halign="center"
        )

        self.present_label = MDLabel(
            text="Present: 0",
            halign="center"
        )

        self.absent_label = MDLabel(
            text="Absent: 0",
            halign="center"
        )

        self.percentage_label = MDLabel(
            text="Overall Attendance: 0%",
            halign="center"
        )

        main_layout.add_widget(self.total_label)
        main_layout.add_widget(self.present_label)
        main_layout.add_widget(self.absent_label)
        main_layout.add_widget(self.percentage_label)

        # BUTTONS
        save_btn = MDRaisedButton(
            text="Save Attendance",
            size_hint=(1, None),
            height=50
        )

        history_btn = MDRaisedButton(
            text="View History",
            size_hint=(1, None),
            height=50
        )

        dashboard_btn = MDRaisedButton(
            text="Dashboard",
            size_hint=(1, None),
            height=50
        )

        save_btn.bind(
            on_release=self.save_attendance
        )

        history_btn.bind(
            on_release=self.open_history
        )

        dashboard_btn.bind(
            on_release=self.open_dashboard
        )

        main_layout.add_widget(save_btn)
        main_layout.add_widget(history_btn)
        main_layout.add_widget(dashboard_btn)

        self.add_widget(main_layout)

        self.load_saved_students()

    # ==========================================
    # SUBJECT MENU
    # ==========================================

    def open_subject_menu(self, instance):

        menu_items = [

            {
                "text": "Python",
                "on_release":
                lambda x="Python":
                self.set_subject(x)
            },

            {
                "text": "Java",
                "on_release":
                lambda x="Java":
                self.set_subject(x)
            },

            {
                "text": "DBMS",
                "on_release":
                lambda x="DBMS":
                self.set_subject(x)
            },

            {
                "text": "AI/ML",
                "on_release":
                lambda x="AI/ML":
                self.set_subject(x)
            }
        ]

        self.menu = MDDropdownMenu(
            caller=instance,
            items=menu_items,
            width_mult=4
        )

        self.menu.open()

    def set_subject(self, subject):

        self.subject_input.text = subject

        self.menu.dismiss()

    # ==========================================
    # MOBILE FRIENDLY STUDENT CARD
    # ==========================================

    def create_student_row(self, roll_no, name):

        card = MDCard(
            orientation="vertical",
            padding=15,
            spacing=15,
            size_hint=(1, None),
            height=260,
            radius=[20]
        )

        roll_label = MDLabel(
            text=f"Roll No: {roll_no}",
            bold=True,
            font_style="H6",
            size_hint_y=None,
            height=30
        )

        name_label = MDLabel(
            text=f"Name: {name}",
            font_style="Subtitle1",
            size_hint_y=None,
            height=30
        )

        attendance_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=20,
            size_hint_y=None,
            height=50
        )

        present_checkbox = MDCheckbox(
            group=f"{roll_no}_{name}"
        )

        absent_checkbox = MDCheckbox(
            group=f"{roll_no}_{name}"
        )

        present_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=5
        )

        present_layout.add_widget(
            MDLabel(text="Present")
        )

        present_layout.add_widget(
            present_checkbox
        )

        absent_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=5
        )

        absent_layout.add_widget(
            MDLabel(text="Absent")
        )

        absent_layout.add_widget(
            absent_checkbox
        )

        attendance_layout.add_widget(
            present_layout
        )

        attendance_layout.add_widget(
            absent_layout
        )

        percentage_label = MDLabel(
            text="Attendance: 0%",
            halign="center",
            size_hint_y=None,
            height=30
        )

        button_layout = MDBoxLayout(
            orientation="horizontal",
            spacing=15,
            size_hint_y=None,
            height=50
        )

        edit_btn = MDRaisedButton(
            text="Edit"
        )

        delete_btn = MDRaisedButton(
            text="Delete"
        )

        button_layout.add_widget(edit_btn)
        button_layout.add_widget(delete_btn)

        present_checkbox.bind(
            active=self.update_counts
        )

        absent_checkbox.bind(
            active=self.update_counts
        )

        delete_btn.bind(
            on_release=lambda x:
            self.delete_student(card)
        )

        card.add_widget(roll_label)
        card.add_widget(name_label)
        card.add_widget(attendance_layout)
        card.add_widget(percentage_label)
        card.add_widget(button_layout)

        self.student_layout.add_widget(card)

        self.students.append({

            "row": card,

            "roll_no": roll_no,

            "name": name,

            "present": present_checkbox,

            "absent": absent_checkbox,

            "percentage_label":
                percentage_label
        })

    # ==========================================
    # LOAD STUDENTS
    # ==========================================

    def load_saved_students(self):

        cursor.execute("""
        SELECT DISTINCT roll_no, name
        FROM attendance
        """)

        records = cursor.fetchall()

        for record in records:

            self.create_student_row(
                record[0],
                record[1]
            )

    # ==========================================
    # ADD STUDENT
    # ==========================================

    def add_student(self, instance):

        roll_no = self.roll_input.text.strip()
        name = self.name_input.text.strip()

        if roll_no == "" or name == "":

            self.show_dialog(
                "Please enter Roll No and Name"
            )

            return

        self.create_student_row(
            roll_no,
            name
        )

        self.roll_input.text = ""
        self.name_input.text = ""

        self.update_counts()

    # ==========================================
    # DELETE STUDENT
    # ==========================================

    def delete_student(self, card):

        self.student_layout.remove_widget(card)

        self.students = [

            student for student in self.students
            if student["row"] != card
        ]

        self.update_counts()

    # ==========================================
    # SEARCH
    # ==========================================

    def search_student(
        self,
        instance,
        value
    ):

        value = value.lower()

        for student in self.students:

            roll_no = (
                student["roll_no"]
                .lower()
            )

            name = (
                student["name"]
                .lower()
            )

            if value in roll_no or value in name:

                student["row"].opacity = 1
                student["row"].disabled = False
                student["row"].height = 260

            else:

                student["row"].opacity = 0
                student["row"].disabled = True
                student["row"].height = 0

    # ==========================================
    # UPDATE COUNTS
    # ==========================================

    def update_counts(self, *args):

        total = len(self.students)

        present = 0
        absent = 0

        for student in self.students:

            if student["present"].active:

                present += 1

                student["percentage_label"].text = (
                    "Attendance: 100%"
                )

            elif student["absent"].active:

                absent += 1

                student["percentage_label"].text = (
                    "Attendance: 0%"
                )

        overall = 0

        if total > 0:

            overall = (
                present / total
            ) * 100

        self.total_label.text = (
            f"Total Students: {total}"
        )

        self.present_label.text = (
            f"Present: {present}"
        )

        self.absent_label.text = (
            f"Absent: {absent}"
        )

        self.percentage_label.text = (
            f"Overall Attendance: "
            f"{overall:.2f}%"
        )

    # ==========================================
    # SAVE ATTENDANCE
    # ==========================================

    def save_attendance(self, instance):

        with open(
            "attendance.csv",
            mode="a",
            newline=""
        ) as file:

            writer = csv.writer(file)

            for student in self.students:

                status = "Not Marked"

                if student["present"].active:

                    status = "Present"

                elif student["absent"].active:

                    status = "Absent"

                cursor.execute("""

                INSERT INTO attendance(

                    attendance_date,
                    subject,
                    roll_no,
                    name,
                    attendance
                )

                VALUES (?, ?, ?, ?, ?)

                """, (

                    self.current_date,
                    self.subject_input.text,
                    student["roll_no"],
                    student["name"],
                    status
                ))

                writer.writerow([

                    self.current_date,
                    self.subject_input.text,
                    student["roll_no"],
                    student["name"],
                    status
                ])

        conn.commit()

        self.show_dialog(
            "Attendance Saved Successfully"
        )

    # ==========================================
    # HISTORY
    # ==========================================

    def open_history(self, instance):

        history_screen = self.manager.get_screen(
            "history"
        )

        history_screen.load_history()

        self.manager.current = "history"

    # ==========================================
    # DASHBOARD
    # ==========================================

    def open_dashboard(self, instance):

        dashboard_screen = self.manager.get_screen(
            "dashboard"
        )

        dashboard_screen.load_dashboard()

        self.manager.current = "dashboard"

    # ==========================================
    # DIALOG
    # ==========================================

    def show_dialog(self, message):

        dialog = MDDialog(
            title="Student Attendance App",
            text=message
        )

        dialog.open()


# ==========================================
# MAIN APP
# ==========================================

class StudentAttendanceApp(MDApp):

    def build(self):

        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Light"

        sm = MDScreenManager()

        sm.add_widget(
            LoginScreen(name="login")
        )

        sm.add_widget(
            AttendanceScreen(name="attendance")
        )

        sm.add_widget(
            HistoryScreen(name="history")
        )

        sm.add_widget(
            DashboardScreen(name="dashboard")
        )

        return sm


# ==========================================
# RUN APP
# ==========================================

StudentAttendanceApp().run()