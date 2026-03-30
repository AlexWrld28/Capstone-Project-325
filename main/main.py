from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from ui.splash import SplashScreen
from ui.login import LoginScreen
from ui.register import RegisterScreen

class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        return sm

if __name__ == '__main__':
    MyApp().run()
