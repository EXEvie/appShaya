from typing import Tuple

from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

from creature.creature import Creature
from ui_components.row import Row


class PowerRow:
    def __init__(self, parent_display_field: TextInput, parent_creature: Creature, size_hint: Tuple[int] = (1, 1)):
        self.layout = GridLayout(cols=2, size_hint=size_hint)
        self.parent_display_field = parent_display_field
        self.parent_creature = parent_creature

        self.double_button = Button(text='Double power', size_hint=(1, 1))
        self.double_button.bind(on_press=self._double_power_button_fired)

        self.add_one_button = Button(text='Add 1 power', size_hint=(1, 1))
        self.add_one_button.bind(on_press=self._add_one_button_fired)

        self.reset_button = Button(text='Reset base power', size_hint=(1, 1))
        self.reset_button.bind(on_press=self._reset_power_button_fired)

        self.layout.add_widget(self.double_button)
        self.layout.add_widget(self.add_one_button)
        self.layout.add_widget(self.reset_button)

    def _double_power_button_fired(self, instance):
        self.parent_creature.double_power()
        self.parent_display_field.text = str(self.parent_creature.displayed_power)

    def _add_one_button_fired(self, instance):
        self.parent_creature.increase_power(1)
        self.parent_display_field.text = str(self.parent_creature.displayed_power)


    def _reset_power_button_fired(self, instance):
        self.parent_creature.reset_power()
        self.parent_display_field.text = str(self.parent_creature.displayed_power)


    def update(self):
        self.power_field.text = getattr(self.parent_creature, "power")
