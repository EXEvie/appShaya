from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

from creature.yaml_save_and_load import save_to_yaml, read_from_yaml


class SaveAndLoadButtonRow():
    def __init__(self, parent_app: App):
        self.layout = BoxLayout(orientation='vertical')
        self.button_layout = BoxLayout()
        self.parent_app = parent_app

        load_button = Button(text='Load', size_hint=(1, 1))
        load_button.bind(on_press=self.load_button_fired)
        save_button = Button(text='Save', size_hint=(1, 1))
        save_button.bind(on_press=self.save_button_fired)

        self.button_layout.add_widget(save_button)
        self.button_layout.add_widget(load_button)
        self.layout.add_widget(self.button_layout)

        self.log_row = self.create_log_row()
        self.layout.add_widget(self.log_row)

    def set_all_rows(self):
        for row in self.parent_app.updateable_rows:
            row.update()

    def save_button_fired(self, instance):
        save_to_yaml(self.parent_app.active_npc, 'npc.yml')
        self.log_row.text = f"{self.parent_app.active_npc.name} has been updated"

    def load_button_fired(self, instance):
        saved_creatures = read_from_yaml('creatures.yml')
        self.set_all_rows()

    def create_log_row(self, font_size: int = 35):
        return TextInput(
            text='',
            background_color=[0, 0, 0, 1],
            foreground_color=[1, 1, 1, 1],
            font_size='{size}sp'.format(size=int(font_size / 2)),
            readonly=True,
            size_hint=(1, 0.5))