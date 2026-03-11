from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivymd.app import MDApp
from modules.currency_module import CurrencyConverter
from modules.database_module import DatabaseManager

Builder.load_string('''
<CurrencyConverterScreen>:
    MDBoxLayout:
        orientation: 'vertical'
        spacing: '10dp'
        padding: '20dp'

        MDTopAppBar:
            title: "Currency Converter"
            left_action_items: [["arrow-left", lambda x: root.go_back()]]
            elevation: 4

        ScrollView:
            MDBoxLayout:
                orientation: 'vertical'
                spacing: '15dp'
                size_hint_y: None
                height: self.minimum_height
                padding: '10dp'

                MDLabel:
                    text: "Convert Currency"
                    font_style: 'H5'
                    halign: 'center'
                    size_hint_y: None
                    height: self.texture_size[1]

                MDTextField:
                    id: amount_input
                    hint_text: "Amount to convert"
                    helper_text: f"Min: {root.converter.MIN_TRANSACTION}, Max: {root.converter.MAX_TRANSACTION}"
                    helper_text_mode: "on_focus"
                    input_filter: 'float'
                    size_hint_x: 0.8
                    pos_hint: {'center_x': 0.5}

                MDBoxLayout:
                    orientation: 'horizontal'
                    spacing: '10dp'
                    size_hint_y: None
                    height: '48dp'

                    MDDropDownItem:
                        id: from_currency
                        text: "From Currency"
                        pos_hint: {'center_y': 0.5}
                        on_release: root.show_currency_menu('from')

                    MDIconButton:
                        icon: "swap-horizontal"
                        pos_hint: {'center_y': 0.5}
                        on_release: root.swap_currencies()

                    MDDropDownItem:
                        id: to_currency
                        text: "To Currency"
                        pos_hint: {'center_y': 0.5}
                        on_release: root.show_currency_menu('to')

                MDRaisedButton:
                    text: "Calculate Conversion"
                    size_hint_x: 0.6
                    pos_hint: {'center_x': 0.5}
                    on_release: root.calculate_conversion()

                MDCard:
                    orientation: 'vertical'
                    size_hint: None, None
                    size: 320, 200
                    pos_hint: {'center_x': 0.5}
                    padding: '15dp'
                    spacing: '10dp'
                    elevation: 2

                    MDLabel:
                        id: result_label
                        text: "Results will appear here"
                        halign: 'center'
                        theme_text_color: 'Secondary'

                    MDLabel:
                        id: fee_label
                        text: ""
                        halign: 'center'
                        font_style: 'Caption'

                    MDLabel:
                        id: net_label
                        text: ""
                        halign: 'center'
                        font_style: 'Subtitle1'
                        theme_text_color: 'Primary'
''')


class CurrencyConverterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.converter = CurrencyConverter()
        self.db = DatabaseManager()
        self.currencies = list(self.converter.CURRENCIES.keys())

    def show_currency_menu(self, field):
        """Show currency selection menu"""
        menu_items = [
            {
                "text": f"{currency}",
                "viewclass": "OneLineListItem",
                "on_release": lambda x=currency: self.set_currency(field, x),
            } for currency in self.currencies
        ]

        from kivymd.uix.menu import MDDropdownMenu
        menu = MDDropdownMenu(
            caller=self.ids[field + '_currency'],
            items=menu_items,
            width_mult=4,
        )
        menu.open()

    def set_currency(self, field, currency):
        self.ids[field + '_currency'].text = currency

    def swap_currencies(self):
        """Swap from and to currencies"""
        from_curr = self.ids.from_currency.text
        to_curr = self.ids.to_currency.text

        if from_curr != "From Currency" and to_curr != "To Currency":
            self.ids.from_currency.text = to_curr
            self.ids.to_currency.text = from_curr

    def calculate_conversion(self):
        """Calculate currency conversion"""
        try:
            amount = float(self.ids.amount_input.text)
            from_curr = self.ids.from_currency.text
            to_curr = self.ids.to_currency.text

            if from_curr == "From Currency" or to_curr == "To Currency":
                self.show_error("Please select currencies")
                return

            result = self.converter.convert_currency(amount, from_curr, to_curr)

            # Update UI with results
            self.ids.result_label.text = f"{amount} {from_curr} = {result['converted_amount']} {to_curr}"
            self.ids.fee_label.text = f"Fee: {result['fee_amount']} {from_curr} ({result['fee_percentage'] * 100}%)"
            self.ids.net_label.text = f"Net Amount: {result['net_amount']} {to_curr}"

            # Save transaction to database (if user is logged in)
            # self.db.save_transaction(user_id, {...})

        except ValueError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error("Conversion failed. Please try again.")
            # Log error to database
            self.db.log_error("Conversion Error", str(e), "")

    def show_error(self, message):
        """Display error message"""
        from kivymd.uix.dialog import MDDialog
        self.dialog = MDDialog(
            title="Error",
            text=message,
            buttons=[
                MDFlatButton(
                    text="OK",
                    on_release=lambda x: self.dialog.dismiss()
                )
            ]
        )
        self.dialog.open()

    def go_back(self):
        self.manager.current = 'dashboard'