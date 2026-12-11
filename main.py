from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.switch import Switch
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.025, 0.035, 0.07, 1)

class CustomX(App):
    def build(self):
        self.layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        self.layout.add_widget(Label(
            text="[b]ROBLOX CUSTOM X[/b]",
            markup=True,
            font_size=28,
            color=(0.1, 0.8, 1, 1)
        ))

        self.layout.add_widget(Label(
            text="ANDROID DEMO CONTROL CENTER",
            font_size=13
        ))

        for name in [
            "Aim Assist Demo",
            "ESP Visualizer",
            "FOV Circle",
            "Wallbang Simulator"
        ]:
            row = BoxLayout(size_hint_y=None, height=55)
            row.add_widget(Label(text=name))
            row.add_widget(Switch())
            self.layout.add_widget(row)

        self.status = Label(
            text="STATUS: READY",
            color=(0.2, 1, 0.5, 1)
        )
        self.layout.add_widget(self.status)

        button = Button(
            text="START DEMO",
            size_hint_y=None,
            height=60
        )
        button.bind(on_press=self.start_demo)
        self.layout.add_widget(button)

        return self.layout

    def start_demo(self, instance):
        self.status.text = "STATUS: DEMO RUNNING"

CustomX().run()
