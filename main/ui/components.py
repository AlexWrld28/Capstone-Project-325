from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class StyledButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.size_hint = (0.8, None)
        self.height = 50
        self.pos_hint = {'center_x': 0.5}
        self.font_size = 18
        self.bold = True

        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0.18, 0.55, 0.9, 1)
        self.color = (1, 1, 1, 1)


class SecondaryButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.size_hint = (0.8, None)
        self.height = 45
        self.pos_hint = {'center_x': 0.5}
        self.font_size = 16

        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0.22, 0.24, 0.3, 1)
        self.color = (0.85, 0.88, 0.95, 1)


class StyledTextInput(TextInput):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.size_hint = (0.8, None)
        self.height = 48
        self.pos_hint = {"center_x": 0.5}
        self.font_size = 16
        self.multiline = False

        self.background_normal = ''
        self.background_active = ''
        self.background_color = (0.16, 0.18, 0.24, 1)

        self.foreground_color = (1, 1, 1, 1)
        self.hint_color = (0.7, 0.74, 0.8, 1)
        self.cursor_color = (0.18, 0.55, 0.9, 1)

        self.padding = [14, 12, 14, 12]



