import os

os.environ['KIVY_NO_CONSOLELOG'] = '0'

from kivy.config import Config

Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '700')
Config.write()

from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from kivy.core.window import Window

# Import your actual modules
try:
    from modules.currency_module import CurrencyConverter
    from modules.investment_module import InvestmentCalculator

    print("✓ Modules imported successfully")
except ImportError as e:
    print(f"✗ Module import error: {e}")
    print("Using placeholder modules")


    # Create placeholder classes if modules don't exist
    class CurrencyConverter:
        def convert_currency(self, amount, from_curr, to_curr):
            return {'converted_amount': amount * 0.79}


    class InvestmentCalculator:
        def calculate_investment(self, plan, initial, monthly, years):
            return {1: {'min_final_value': initial * 1.1}}

Builder.load_string('''
<LoginScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: 50

        Label:
            text: 'PHONYT FINANCE'
            font_size: 32
            color: 1, 0, 0, 1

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

<DashboardScreen>:
    BoxLayout:
        orientation: 'vertical'

        Label:
            text: 'DASHBOARD'
            font_size: 28
            color: 0, 0, 1, 1

        GridLayout:
            cols: 2
            padding: 30
            spacing: 20

            Button:
                text: 'Currency\\nConverter'
                on_press: root.go_to_currency()

            Button:
                text: 'Investment\\nCalculator'
                on_press: root.go_to_investment()

            Button:
                text: 'My\\nProfile'
                on_press: root.go_to_profile()

            Button:
                text: 'LOGOUT'
                background_color: 1, 0, 0, 1
                on_press: root.logout()

<CurrencyConverterScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: 20

        Label:
            text: 'Currency Converter'
            font_size: 24

        TextInput:
            id: amount
            hint_text: 'Amount (300-5000)'

        TextInput:
            id: from_curr
            hint_text: 'From (USD)'
            text: 'USD'

        TextInput:
            id: to_curr
            hint_text: 'To (GBP)'
            text: 'GBP'

        Button:
            text: 'CONVERT'
            on_press: root.convert()

        Label:
            id: result
            text: 'Result:'

        Button:
            text: 'BACK'
            on_press: root.go_back()

<InvestmentCalculatorScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: 20

        Label:
            text: 'Investment Calculator'
            font_size: 24

        TextInput:
            id: initial
            hint_text: 'Initial Amount'
            text: '1000'

        TextInput:
            id: monthly
            hint_text: 'Monthly Amount'
            text: '100'

        TextInput:
            id: years
            hint_text: 'Years'
            text: '5'

        Button:
            text: 'CALCULATE'
            on_press: root.calculate()

        Label:
            id: result
            text: 'Results:'

        Button:
            text: 'BACK'
            on_press: root.go_back()
''')


class LoginScreen(Screen):
    def login(self):
        self.manager.current = 'dashboard'


class DashboardScreen(Screen):
    def go_to_currency(self):
        if 'currency' not in self.manager.screen_names:
            self.manager.add_widget(CurrencyConverterScreen(name='currency'))
        self.manager.current = 'currency'

    def go_to_investment(self):
        if 'investment' not in self.manager.screen_names:
            self.manager.add_widget(InvestmentCalculatorScreen(name='investment'))
        self.manager.current = 'investment'

    def go_to_profile(self):
        print("Profile screen not implemented yet")

    def logout(self):
        self.manager.current = 'login'


class CurrencyConverterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.converter = CurrencyConverter()

    def convert(self):
        try:
            amount = float(self.ids.amount.text)
            from_curr = self.ids.from_curr.text
            to_curr = self.ids.to_curr.text

            result = self.converter.convert_currency(amount, from_curr, to_curr)
            self.ids.result.text = f"Result: {result['converted_amount']:.2f}"
        except Exception as e:
            self.ids.result.text = f"Error: {str(e)}"

    def go_back(self):
        self.manager.current = 'dashboard'


class InvestmentCalculatorScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.calculator = InvestmentCalculator()

    def calculate(self):
        try:
            initial = float(self.ids.initial.text)
            monthly = float(self.ids.monthly.text)
            years = int(self.ids.years.text)

            results = self.calculator.calculate_investment('Option1', initial, monthly, years)

            if years in results:
                data = results[years]
                self.ids.result.text = f"Final Value: £{data['min_final_value']:.2f}"
            else:
                self.ids.result.text = "Calculation error"
        except Exception as e:
            self.ids.result.text = f"Error: {str(e)}"

    def go_back(self):
        self.manager.current = 'dashboard'


class IntegratedApp(MDApp):
    def build(self):
        Window.size = (400, 700)

        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(DashboardScreen(name='dashboard'))

        return sm


if __name__ == '__main__':
    IntegratedApp().run()