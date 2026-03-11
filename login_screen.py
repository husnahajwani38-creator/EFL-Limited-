from kivy.uix.screenmanager import Screen
from kivy.lang import Builder

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel

Builder.load_string('''
<LoginScreen>:
    MDBoxLayout:
        orientation: 'vertical' 
        padding: '40dp'
        spacing: '20dp'

        MDLabel:
            text: "Phonyt Finance"
            font_style: 'H3'
            halign: 'center'
            size_hint_y: None
            height: self.texture_size[1]

        MDTextField:
            id: username
            hint_text: "Username"
            icon_right: "account"
            size_hint_x: 0.8
            pos_hint: {'center_x': 0.5}

        MDTextField:
            id: password
            hint_text: "Password"
            icon_right: "key"
            password: True
            size_hint_x: 0.8
            pos_hint: {'center_x': 0.5}

        MDRaisedButton:
            text: "Login"
            size_hint_x: 0.6
            pos_hint: {'center_x': 0.5}
            on_release: root.login()

        MDLabel:
            text: "Demo Credentials: admin / password"
            halign: 'center'
            font_style: 'Caption'
            theme_text_color: 'Secondary'
''')


class LoginScreen(Screen):
    def login(self):
        username = self.ids.username.text
        password = self.ids.password.text

        # Simple authentication (replace with proper auth)
        if username and password:
            self.manager.current = 'dashboard'