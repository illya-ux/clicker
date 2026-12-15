from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.properties import NumericProperty, StringProperty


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
    click_count = NumericProperty(0)
    destroyed_count = NumericProperty(0)
    current_planet = NumericProperty(0)

    def __init__(self, **kw):
        super().__init__(**kw)
        self.planets = {
            'moon': [["assets/luna.png", "assets/luna_1.png", "assets/luna_2.png", "assets/luna_3.png"], 10],
            'mars': [["assets/mars.png", "assets/mars1.png", "assets/mars2.png", "assets/mars3.png"], 20],
            'upiter': [["assets/upiter.png", "assets/upiter1.png", "assets/upiter2.png", "assets/upiter3.png"], 30],
            'neptun': [["assets/neptun.png", "assets/neptun1.png", "assets/neptun2.png", "assets/neptun3.png"], 40],
        }
        self.order_planet = ['moon', 'mars', 'upiter', 'neptun']

        planet_key = self.order_planet[0]
        imgs, hp = self.planets[planet_key]
        self.ids.planet.set_planet(imgs, hp)
        self.ids.strenth_label.text = str(hp)

    def back(self):
        self.manager.current = "menu"

    def click(self):
        self.click_count += 1

        if self.click_count == 10:
            self.click_power = 2

    def planet_destroyed(self):
        self.destroyed_count += 1
        self.current_planet += 1

        if self.current_planet >= len(self.order_planet):
            self.manager.current = "victory"
            return

        next_key = self.order_planet[self.current_planet]
        self.ids.planet.reset(self.planets[next_key])
        self.ids.strenth_label.text = str(self.ids.planet.strenth)


class ScreenVictory(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)


class ScreenShop(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)

    def back(self):
        self.manager.current = "menu"


class Planet(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.images = [
            "assets/luna.png",
            "assets/luna_1.png",
            "assets/luna_2.png",
            "assets/luna_3.png",
        ]
        self.strenth = 10
        self.first_strenth = self.strenth
        self.update_image()

    def set_planet(self, images, strenth):
        self.images = images
        self.first_strenth = strenth
        self.strenth = strenth
        self.update_image()

    def update_image(self):
        percent = (self.strenth * 100) // self.first_strenth

        if percent > 75:
            img = self.images[0]
        elif percent > 50:
            img = self.images[1]
        elif percent > 25:
            img = self.images[2]
        else:
            img = self.images[3]

        self.background_normal = img
        self.background_down = img

    def click(self):
        game_screen = self.parent.parent
        self.strenth -= game_screen.click_power

        if self.strenth <= 0:
            game_screen.planet_destroyed()
        else:
            self.update_image()
            game_screen.ids.strenth_label.text = str(self.strenth)

        game_screen.click()

    def reset(self, new_planet):
        images, base_strenth = new_planet
        self.images = images
        self.first_strenth = base_strenth + 20
        self.strenth = self.first_strenth
        self.update_image()


class ScreenSettings(Screen):
    pass


class ClickerApp(App):
    def build(self):
        screen_menu = ScreenMenu(name="menu")
        screen_game = ScreenGame(name="game")
        screen_shop = ScreenShop(name="shop")
        screen_settings = ScreenSettings(name="settings")
        screen_victory = ScreenVictory(name="victory")

        screen_manager = ScreenManager()
        screen_manager.add_widget(screen_menu)
        screen_manager.add_widget(screen_game)
        screen_manager.add_widget(screen_shop)
        screen_manager.add_widget(screen_settings)
        screen_manager.add_widget(screen_victory)

        return screen_manager


Window.size = (350, 810)
Window.top = 30
app = ClickerApp()

app.run()