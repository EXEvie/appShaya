from typing import Tuple

from kivy.app import App
from kivy.uix.textinput import TextInput

from creature.creature import Creature
from creature.scute_swarm import ScuteSwarm
from ui_components.constants import FONT_SIZE, TEXT_FIELD_BACKGROUND_COLOUR
from ui_components.row import Row


class TextFieldRow(Row):
    def __init__(self, label_text: str, parent_class: Creature | ScuteSwarm, related_field_name: str, size_hint: Tuple[float, float] = [1, 1]):
        super().__init__(label_text, related_field_name, size_hint)
        self.parent_class = parent_class
        self.text_field = TextInput(
            text=getattr(self.parent_class, self.related_field_name),
            background_color=TEXT_FIELD_BACKGROUND_COLOUR,
            font_size='{size}sp'.format(size=int(FONT_SIZE / 2)),
            readonly=False,
            # input_type='number',
            size_hint=(0.3, 1)
        )
        self.text_field.bind(
            focus=self._update_class_field_on_text_unfocus
        )
        self.layout.add_widget(self.text_field)

    def _update_class_field_on_text_unfocus(self,instance, value):
        setattr(self.parent_class, self.related_field_name, instance.text)

    def update(self):
        self.text_field.text = getattr(self.parent_class, self.related_field_name)