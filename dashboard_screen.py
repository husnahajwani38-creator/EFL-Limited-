import os

os.environ['KIVY_NO_CONSOLELOG'] = '0'

from kivy.config import Config

Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '700')
Config.set('graphics', 'resizable', '0')
Config.write()

from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from kivy.core.window import Window

# ALL SCREENS DEFINED IN ONE FILE
Builder.load_string('''
# LOGIN SCREEN
<LoginScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: 50
        spacing: 20

        Label:
            text: 'PHONYT FINANCE'
            font_size: 32
            color: 1, 0, 0, 1
            size_hint_y: None
            height: 60

        TextInput:
            id: username
            hint_text: 'Username'
            size_hint_y: None
            height: 40

        TextInput:
            id: password
            hint_text: 'Password'
            password: True
            size_hint_y: None
            height: 40

        Button:
            text: 'LOGIN'
            size_hint_y: None
            height: 50
            background_color: 0, 1, 0, 1
            on_press: root.login()

        Label:
            text: 'Use: any username/password'
            color: 0.5, 0.5, 0.5, 1

# DASHBOARD SCREEN
<DashboardScreen>:
    BoxLayout:
        orientation: 'vertical'

        Label:
            text: 'DASHBOARD'
            font_size: 28
            color: 0, 0, 1, 1
            size_hint_y: None
            height: 60
            bold: True

        GridLayout:
            cols: 2
            padding: 30
            spacing: 20

            Button:
                text: 'Currency\\nConverter'
                background_color: 0.2, 0.6, 0.2, 1
                on_press: root.go_to_currency()

            Button:
                text: 'Investment\\nCalculator'
                background_color: 0.2, 0.6, 0.2, 1
                on_press: root.go_to_investment()

            Button:
                text: 'My\\nProfile'
                background_color: 0.2, 0.6, 0.2, 1
                on_press: root.go_to_profile()

            Button:
                text: 'LOGOUT'
                background_color: 0.8, 0.2, 0.2, 1
                on_press: root.logout()

        Label:
            text: 'Dashboard loaded successfully!'
            color: 0, 0, 0, 1
            size_hint_y: None
            height: 30

# CURRENCY CONVERTER SCREEN
<CurrencyConverterScreen>:
    BoxLayout:
        orientation: 'vertical'

        Label:
            text: 'CURRENCY CONVERTER'
            font_size: 24
            color: 0, 0.5, 0, 1
            size_hint_y: None
            height: 60

        BoxLayout:
            orientation: 'vertical'
            padding: 30
            spacing: 20

            Label:
                text: 'Convert USD to GBP'
                font_size: 18

            TextInput:
                id: usd_amount
                hint_text: 'Enter USD amount'
                multiline: False
                input_filter: 'float'
                size_hint_y: None
                height: 40

            Button:
                text: 'CONVERT'
                size_hint_y: None
                height: 50
                background_color: 0, 0.5, 1, 1
                on_press: root.convert()

            Label:
                id: result_label
                text: 'Result: £0.00'
                font_size: 20
                color: 1, 0, 0, 1

        Button:
            text: 'BACK TO DASHBOARD'
            size_hint_y: None
            height: 50
            background_color: 0.8, 0.2, 0.2, 1
            on_press: root.go_back()

# INVESTMENT CALCULATOR SCREEN
<InvestmentCalculatorScreen>:
    BoxLayout:
        orientation: 'vertical'

        Label:
            text: 'INVESTMENT CALCULATOR'
            font_size: 24
            color: 0.5, 0, 0.5, 1
            size_hint_y: None
            height: 60

        BoxLayout:
            orientation: 'vertical'
            padding: 30
            spacing: 15

            Label:
                text: 'Initial Investment (£):'

            TextInput:
                id: initial_investment
                text: '1000'
                multiline: False
                input_filter: 'float'
                size_hint_y: None
                height: 40

            Label:
                text: 'Monthly Investment (£):'

            TextInput:
                id: monthly_investment
                text: '100'
                multiline: False
                input_filter: 'float'
                size_hint_y: None
                height: 40

            Label:
                text: 'Years:'

            TextInput:
                id: years
                text: '5'
                multiline: False
                input_filter: 'int'
                size_hint_y: None
                height: 40

            Button:
                text: 'CALCULATE'
                size_hint_y: None
                height: 50
                background_color: 0, 0.5, 1, 1
                on_press: root.calculate()

            Label:
                id: result_label
                text: 'Results will appear here'
                font_size: 16

        Button:
            text: 'BACK TO DASHBOARD'
            size_hint_y: None
            height: 50
            background_color: 0.8, 0.2, 0.2, 1
            on_press: root.go_back()

# PROFILE SCREEN
<ProfileScreen>:
    BoxLayout:
        orientation: 'vertical'

        Label:
            text: 'MY PROFILE'
            font_size: 24
            color: 0, 0, 1, 1
            size_hint_y: None
            height: 60

        BoxLayout:
            orientation: 'vertical'
            padding: 30
            spacing: 20

            Label:
                text: 'Name: John Doe'
                font_size: 18

            Label:
                text: 'Email: john@example.com'
                font_size: 18

            Label:
                text: 'Member Since: 2024'
                font_size: 18

            Label:
                text: 'Total Investments: £15,000'
                font_size: 18
                color: 0, 0.5, 0, 1

        Button:
            text: 'BACK TO DASHBOARD'
            size_hint_y: None
            height: 50
            background_color: 0.8, 0.2, 0.2, 1
            on_press: root.go_back()
''')


# LOGIN SCREEN CLASS
class LoginScreen(Screen):
    def login(self):
        print("LOGIN: Switching to dashboard")
        self.manager.current = 'dashboard'


# DASHBOARD SCREEN CLASS
class DashboardScreen(Screen):
    def go_to_currency(self):
        print("DASHBOARD: Going to currency converter")
        # Add screen if not exists
        if 'currency' not in self.manager.screen_names:
            self.manager.add_widget(CurrencyConverterScreen(name='currency'))
        self.manager.current = 'currency'

    def go_to_investment(self):
        print("DASHBOARD: Going to investment calculator")
        # Add screen if not exists
        if 'investment' not in self.manager.screen_names:
            self.manager.add_widget(InvestmentCalculatorScreen(name='investment'))
        self.manager.current = 'investment'

    def go_to_profile(self):
        print("DASHBOARD: Going to profile")
        # Add screen if not exists
        if 'profile' not in self.manager.screen_names:
            self.manager.add_widget(ProfileScreen(name='profile'))
        self.manager.current = 'profile'

    def logout(self):
        print("DASHBOARD: Logging out")
        self.manager.current = 'login'


# CURRENCY CONVERTER CLASS
class CurrencyConverterScreen(Screen):
    def convert(self):
        try:
            usd_amount = float(self.ids.usd_amount.text)
            # Simple conversion: 1 USD = 0.79 GBP
            gbp_amount = usd_amount * 0.79
            self.ids.result_label.text = f"Result: £{gbp_amount:.2f}"
            print(f"CURRENCY: Converted ${usd_amount:.2f} to £{gbp_amount:.2f}")
        except ValueError:
            self.ids.result_label.text = "ERROR: Enter valid number!"

    def go_back(self):
        print("CURRENCY: Going back to dashboard")
        self.manager.current = 'dashboard'


# INVESTMENT CALCULATOR CLASS
class InvestmentCalculatorScreen(Screen):
    def calculate(self):
        try:
            initial = float(self.ids.initial_investment.text)
            monthly = float(self.ids.monthly_investment.text)
            years = int(self.ids.years.text)

            # Simple calculation: total = initial + (monthly * 12 * years)
            total_invested = initial + (monthly * 12 * years)

            # Simple 5% annual return
            future_value = initial
            for year in range(years):
                future_value = future_value * 1.05 + (monthly * 12)

            profit = future_value - total_invested

            result_text = f"""Total Invested: £{total_invested:,.2f}
Future Value: £{future_value:,.2f}
Estimated Profit: £{profit:,.2f}"""

            self.ids.result_label.text = result_text
            print(f"INVESTMENT: Calculated for {years} years")

        except ValueError:
            self.ids.result_label.text = "ERROR: Enter valid numbers!"

    def go_back(self):
        print("INVESTMENT: Going back to dashboard")
        self.manager.current = 'dashboard'


# PROFILE SCREEN CLASS
class ProfileScreen(Screen):
    def go_back(self):
        print("PROFILE: Going back to dashboard")
        self.manager.current = 'dashboard'


# MAIN APP CLASS
class CompleteApp(MDApp):
    def build(self):
        Window.size = (400, 700)

        # Create screen manager
        sm = ScreenManager()

        # Add all screens
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(CurrencyConverterScreen(name='currency'))
        sm.add_widget(InvestmentCalculatorScreen(name='investment'))
        sm.add_widget(ProfileScreen(name='profile'))

        print(f"SCREENS: Added {len(sm.screens)} screens")

        return sm

    def on_start(self):
        print("APP: Started successfully!")
        print("Click buttons to navigate between screens")


if __name__ == '__main__':
    print("=" * 60)
    print("COMPLETE APP - All screens working!")
    print("=" * 60)
    CompleteApp().run()