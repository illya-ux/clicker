from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.properties import NumericProperty


class ScreenMenu(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

    def go_game(self):
        self.manager.current = "game"

    def go_shop(self):
        self.manager.current = "shop"

    def go_settings(self):
        self.manager.current = "settings"


class ScreenGame(Screen):
    click_power = NumericProperty(1)

    def __init__(self, **kw):
        super().__init__(**kw)
        self.click_count = 0
        self.destroyed_count = 0

    def back(self):
        self.manager.current = "menu"

    def click(self):
        self.click_count += 1
        self.ids.count_click_label.text = str(self.click_count)

        if self.click_count == 10:
            self.click_power = 2

    def planet_destroyed(self):
        self.destroyed_count += 1
        self.ids.destroyed_label.text = str(self.destroyed_count)


class ScreenShop(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

    def back(self):
        self.manager.current = "menu"


class Planet(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.strenth = 10
        self.first_strenth = self.strenth

    def update_image(self):
        percent = (self.strenth * 100) // self.first_strenth

        if percent > 75:
            img = 'assets/luna.png'
        elif percent > 50:
            img = 'assets/luna_1.png'
        elif percent > 25:
            img = 'assets/luna_2.png'
        else:
            img = 'assets/luna_3.png'

        self.background_normal = img
        self.background_down = img

    def click(self):
        game_screen = self.parent.parent
        self.strenth -= game_screen.click_power

        if self.strenth <= 0:
            game_screen.planet_destroyed()
            self.first_strenth += 10
            self.strenth = self.first_strenth
            self.background_normal = 'assets/luna.png'
            self.background_down = 'assets/luna.png'
        else:
            self.update_image()

        game_screen.ids.strenth_label.text = str(self.strenth)
        game_screen.click()


class ScreenSettings(Screen):
    pass


class ClickerApp(App):
    def build(self):
        screen_menu = ScreenMenu(name="menu")
        screen_game = ScreenGame(name="game")
        screen_shop = ScreenShop(name="shop")
        screen_settings = ScreenSettings(name="settings")

        screen_manager = ScreenManager()
        screen_manager.add_widget(screen_menu)
        screen_manager.add_widget(screen_game)
        screen_manager.add_widget(screen_shop)
        screen_manager.add_widget(screen_settings)

        return screen_manager


Window.size = (350, 810)
Window.top = 30
app = ClickerApp()

app.run()