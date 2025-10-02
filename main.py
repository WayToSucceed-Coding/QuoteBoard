from kivy.app import App
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout

class QuoteBoardApp(App):
    def build(self):
        self.layout = FloatLayout()

        # Text input for quote
        self.quote_input = TextInput(hint_text="Type your quote here...",
                                     size_hint=(0.8, 0.2),
                                     pos_hint={'x':0.1, 'y':0.6})
        self.layout.add_widget(self.quote_input)

        # Save button
        save_btn = Button(text="Save Quote Board",
                          size_hint=(0.4, 0.1),
                          pos_hint={'x':0.3, 'y':0.4})
        save_btn.bind(on_press=self.save_board)
        self.layout.add_widget(save_btn)

        return self.layout

    def save_board(self, instance):
        # Popup to confirm save
        box = BoxLayout(orientation='vertical', padding=10, spacing=10)
        btn = Button(text="Confirm Save")

        popup = Popup(title="Save Quote Board",
                      content=box,
                      size_hint=(0.5,0.3))

        def do_save(instance):
            self.quote_input.export_to_png("quote_board.png")
            popup.dismiss()

        btn.bind(on_press=do_save)
        box.add_widget(btn)
        popup.open()

QuoteBoardApp().run()
