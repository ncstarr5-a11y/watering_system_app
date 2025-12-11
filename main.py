import kivy
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.core.text import LabelBase

# Set window size and position
width = 400
height = 650
Window.size = (width, height)

# Center the window on the screen
screen_width = Window.system_size[0]
Window.left = 100
Window.top = 100

# Register custom fonts
LabelBase.register(name='TikTokRegular',
                   fn_regular='fonts/TikTok_Sans/static/TikTokSans-Regular.ttf')
LabelBase.register(name='TikTokBold',
                   fn_regular='fonts/TikTok_Sans/static/TikTokSans-Bold.ttf')
LabelBase.register(name='TikTokSemiBold',
                   fn_regular='fonts/TikTok_Sans/static/TikTokSans-SemiBold.ttf')
#
Builder.load_file("main.kv")

# Load the KV file
class MainWindow(BoxLayout):
    pass

# Define the main application class
class MyMainApp(App):
    def build(self):
        return MainWindow()
   
# Run the application   
if __name__ == "__main__":
    MyMainApp().run()