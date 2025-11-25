from typing import Tuple

from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

from creature.creature import Creature
from ui_components.constants import TEXT_FIELD_BACKGROUND_COLOUR, FONT_SIZE


class CounterRow:
    def __init__(self, parent_display_field: TextInput, parent_creature: Creature, size_hint: Tuple[int] = (1, 1)):
        self.parent_display_field = parent_display_field
        self.parent_creature = parent_creature
        self.layout = GridLayout(cols=2, size_hint=size_hint)

        self.counter_count = TextInput(
            text=str(self.parent_creature.counters),
            background_color=TEXT_FIELD_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            input_type='number',
            size_hint=(1, 1)
        )

        self.double_button = Button(text='Double counters', size_hint=(1, 1))
        self.double_button.bind(on_press=self._double_counters_button_fired)

        self.add_one_button = Button(text='Add 1 counter', size_hint=(1, 1))
        self.add_one_button.bind(on_press=self._add_one_counter_button_fired)

        self.remove_one_button = Button(text='Remove 1 counter', size_hint=(1, 1))
        self.remove_one_button.bind(on_press=self._remove_one_counter_button_fired)

        self.layout.add_widget(self.counter_count)
        self.layout.add_widget(self.double_button)
        self.layout.add_widget(self.add_one_button)
        self.layout.add_widget(self.remove_one_button)

        self.counter_count.bind(
            focus=self._update_counter_field_on_text_unfocus
        )

    def _update_counter_field_on_text_unfocus(self,instance, value):
        setattr(self.parent_creature, "counters", instance.text)

    def _double_counters_button_fired(self, instance):
        self.parent_creature.double_counters()
        self.counter_count.text = str(self.parent_creature.counters)
        self.parent_display_field.text = str(self.parent_creature.displayed_power)

    def _add_one_counter_button_fired(self, instance):
        self.parent_creature.add_counters(1)
        self.counter_count.text = str(self.parent_creature.counters)
        self.parent_display_field.text = str(self.parent_creature.displayed_power)

    def _remove_one_counter_button_fired(self, instance):
        self.parent_creature.remove_counters(1)
        self.counter_count.text = str(self.parent_creature.counters)
        self.parent_display_field.text = str(self.parent_creature.displayed_power)

    def update(self):
        self.counter_count.text = getattr(self.parent_creature, "counters")
