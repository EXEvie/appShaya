from typing import Tuple

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput

from ui_components.constants import LABEL_BACKGROUND_COLOUR, FONT_SIZE


class Row:
    def __init__(
            self,
            label_text: str = None,
            related_field_name: str = None,
            size_hint: Tuple[float, float] = [1,1]
    ):
        self.label_text = label_text
        if self.label_text:
            self.label = self._create_read_only_label(label_text)
        else:
            self.label = None
        self.related_field_name = related_field_name
        self.layout = BoxLayout(size_hint=size_hint)
        if self.label:
            self.layout.add_widget(self.label)

    def _create_read_only_label(self, label_text: str):
        return TextInput(
            text=label_text,
            background_color=LABEL_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=True,
            size_hint=(0.2, 1)
        )