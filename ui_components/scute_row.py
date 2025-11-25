from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

from creature.scute_swarm import ScuteSwarm
from ui_components.text_field import TextFieldRow


class CountRow(TextFieldRow):
    def __init__(self, label_text: str, parent_class: ScuteSwarm, related_field_name: str):
        super().__init__(label_text, parent_class, related_field_name)

    def _update_class_field_on_text_unfocus(self, instance, value):
        setattr(self.parent_class, self.related_field_name, instance.text)
        if self.related_field_name == "old_scutes" or self.related_field_name == "new_scutes":
            self.parent_class.update_count()

    def update(self):
        self.text_field.text = getattr(self.parent_class, self.related_field_name)


class ScuteRow:
    def __init__(self, scute_swarm: ScuteSwarm):
            self.layout = BoxLayout(orientation='horizontal')
            self.separated_layout = BoxLayout(orientation='vertical', size_hint=(0.7, 1))
            self.button_layout = BoxLayout(orientation='vertical', size_hint=(0.3, 1))
            self.scute_swarm = scute_swarm

            self.scute_count = CountRow(
                label_text="Scute Swarm",
                parent_class=self.scute_swarm,
                related_field_name="count",
            )

            self.new_scute_count = CountRow(
                label_text="New Scutes",
                parent_class=self.scute_swarm,
                related_field_name="new_scutes",
            )

            self.old_scute_count = CountRow(
                label_text="Old Scutes",
                parent_class=self.scute_swarm,
                related_field_name="old_scutes",
            )

            double_button = Button(text='Swarm', size_hint=(1, 1))
            double_button.bind(on_press=self._double_button_fired)

            haste_button = Button(text='Hasten', size_hint=(1, 1))
            haste_button.bind(on_press=self._haste_button_fired)

            self.layout.add_widget(self.scute_count.layout)

            self.separated_layout.add_widget(self.new_scute_count.layout)
            self.separated_layout.add_widget(self.old_scute_count.layout)
            self.layout.add_widget(self.separated_layout)

            self.button_layout.add_widget(double_button)
            self.button_layout.add_widget(haste_button)
            self.layout.add_widget(self.button_layout)

    def _double_button_fired(self, instance):
        self.scute_swarm.add_scutes()
        self.new_scute_count.text_field.text = getattr(self.scute_swarm, "new_scutes")
        self.scute_count.text_field.text = getattr(self.scute_swarm, "count")

    def _haste_button_fired(self, instance):
        self.scute_swarm.hasten_scutes()
        self.old_scute_count.text_field.text = getattr(self.scute_swarm, "old_scutes")
        self.new_scute_count.text_field.text = getattr(self.scute_swarm, "new_scutes")

    def update(self):
        self.scute_swarm.update_count()
        self.scute_count.text = getattr(self.scute_swarm, "count")

