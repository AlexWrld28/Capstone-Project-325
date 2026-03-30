from kivy.graphics import Color, RoundedRectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget

from ui.base_screen import BaseScreen
from ui.components import StyledButton, StyledTextInput, SecondaryButton


class LoginScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = BoxLayout(
            orientation='vertical',
            padding=[25, 40, 25, 40]
        )

        root.add_widget(Widget())

        card = BoxLayout(
            orientation='vertical',
            spacing=16,
            padding=[25, 25, 25, 25],
            size_hint=(1, None),
            height=360
        )

        with card.canvas.before:
            Color(0.12, 0.14, 0.19, 1)
            self.card_rect = RoundedRectangle(pos=card.pos, size=card.size, radius=[20])
        card.bind(pos=self.update_card, size=self.update_card)

        title = Label(
            text='Welcome Back',
            font_size=28,
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(1, None),
            height=40
        )

        subtitle = Label(
            text='Sign in to continue',
            font_size=15,
            color=(0.72, 0.76, 0.82, 1),
            size_hint=(1, None),
            height=28
        )

        username = (StyledTextInput(hint_text="Username"))
        password = (StyledTextInput(hint_text="Password", password=True))

        login_btn = StyledButton(text='Login')
        register_btn = SecondaryButton(text='Go to Register')

        # navigation button
        register_btn.bind(on_press=self.go_to_register)

        card.add_widget(title)
        card.add_widget(subtitle)
        card.add_widget(Widget(size_hint=(1, None), height=8))
        card.add_widget(username)
        card.add_widget(password)
        card.add_widget(Widget(size_hint=(1, None), height=6))
        card.add_widget(login_btn)
        card.add_widget(register_btn)

        root.add_widget(card)
        root.add_widget(Widget())

        self.add_widget(root)

    def update_card(self, instance, *args):
        self.card_rect.pos = instance.pos
        self.card_rect.size = instance.size

    def go_to_register(self, instance):
        self.manager.current = 'register'