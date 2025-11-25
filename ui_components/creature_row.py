from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput

from creature.creature import Creature
from ui_components.constants import DISPLAYED_POWER_COLUMN_SIZE_HINT, COUNTERS_COLUMN_SIZE_HINT, \
    POWER_BUTTONS_COLUMN_SIZE_HINT, LABEL_BACKGROUND_COLOUR, FONT_SIZE, TEXT_FIELD_BACKGROUND_COLOUR, \
    NAME_COLUMN_SIZE_HINT, POWER_LAYOUT_SIZE_HINT, CREATURE_NAME_BACKGROUND_COLOUR
from ui_components.counter_row import CounterRow
from ui_components.power_row import PowerRow

class CreatureRow():
    def __init__(self, creature: Creature):
        self.creature = creature
        self.layout = BoxLayout(orientation='horizontal')
        self.label_field = TextInput(
            text=self.creature.name,
            background_color=CREATURE_NAME_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=True,
            size_hint=NAME_COLUMN_SIZE_HINT
        )
        self.displayed_power_field = TextInput(
            text=str(self.creature.displayed_power),
            background_color=TEXT_FIELD_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=True,
            input_type='number',
            size_hint=DISPLAYED_POWER_COLUMN_SIZE_HINT
        )


        self.displayed_power_field.bind(
            focus=self._update_power_field_on_text_unfocus
        )

        self.counter_fields = CounterRow(
            parent_display_field=self.displayed_power_field,
            parent_creature=self.creature,
            size_hint=COUNTERS_COLUMN_SIZE_HINT
        )

        self.power_fields = PowerRow(
            parent_display_field=self.displayed_power_field,
            parent_creature=self.creature,
            size_hint=POWER_BUTTONS_COLUMN_SIZE_HINT
        )


        self.power_layout = BoxLayout(orientation='vertical', size_hint=POWER_LAYOUT_SIZE_HINT)
        self.power_layout.add_widget(self.displayed_power_field)
        self.power_layout.add_widget(self.power_fields.layout)

        self.layout.add_widget(self.label_field)
        self.layout.add_widget(self.power_layout)
        self.layout.add_widget(self.counter_fields.layout)

    def _update_power_field_on_text_unfocus(self,instance, value):
        setattr(self.creature, self.creature.displayed_power, instance.text)

    def update(self):
        self.displayed_power_field.text = getattr(self.creature, self.creature.displayed_power)
        