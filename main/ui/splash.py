from kivy.graphics import Color, Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import Screen
from kivy.uix.widget import Widget

from ui.base_screen import BaseScreen
from ui.components import StyledButton, SecondaryButton


class SplashScreen(BaseScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


        root = BoxLayout(
            orientation='vertical',
            padding=[30, 50, 30, 50],
            spacing=20
        )

        root.add_widget(Widget())

        title = Label(
            text="TrainTime",
            font_size=34,
            bold=True,
            color=(1, 1, 1, 1),
            size_hint=(1, None),
            height=50
        )

        subtitle = Label(
            text="Never miss your stop again",
            font_size=16,
            color=(0.78, 0.82, 0.88, 1),
            halign='center',
            valign='middle',
            size_hint=(1, None),
            height=40
        )
        subtitle.bind(size=lambda instance, value: setattr(instance, 'text_size', value))

        start_btn = StyledButton(text="Get Started")
        login_btn = SecondaryButton(text="I already have an account")

        start_btn.bind(on_press=self.go_to_register)
        login_btn.bind(on_press=self.go_to_login)

        root.add_widget(title)
        root.add_widget(subtitle)
        root.add_widget(Widget(size_hint=(1, None), height=20))
        root.add_widget(start_btn)
        root.add_widget(login_btn)

        root.add_widget(Widget())

        self.add_widget(root)

    def go_to_login(self, instance):
        self.manager.current = 'login'

    def go_to_register(self, instance):
        self.manager.current = 'register'
