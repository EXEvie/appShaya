from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput

from ui_components.constants import LABEL_BACKGROUND_COLOUR, FONT_SIZE, NAME_COLUMN_SIZE_HINT, POWER_LAYOUT_SIZE_HINT, \
    COUNTERS_COLUMN_SIZE_HINT


class HeaderRow:
    def __init__(self):
        self.row_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.3))
        self.name_header = TextInput(
            text='Creature Name',
            background_color=LABEL_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=True,
            size_hint=NAME_COLUMN_SIZE_HINT
        )
        self.power_header = TextInput(
            text= 'Power',
            background_color=LABEL_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=True,
            size_hint=POWER_LAYOUT_SIZE_HINT
        )
        self.counter_header = TextInput(
            text= 'Counters',
            background_color=LABEL_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=True,
            size_hint=COUNTERS_COLUMN_SIZE_HINT
        )

        self.row_layout.add_widget(self.name_header)
        self.row_layout.add_widget(self.power_header)
        self.row_layout.add_widget(self.counter_header)