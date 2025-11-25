from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

from creature.creature import Creature
from creature.scute_swarm import ScuteSwarm
from ui_components.creature_row import CreatureRow
from ui_components.header_row import HeaderRow
from ui_components.save_and_load_buttons import SaveAndLoadButtonRow
from ui_components.scute_row import ScuteRow


class MainApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title = 'Commander tracker'
        self.main_panel = BoxLayout(orientation='vertical')

        self.hydra = Creature('Hydra')
        self.creature_1 = Creature('Creature 1')
        self.creature_2 = Creature('Creature 2')
        self.creature_3 = Creature('Creature 3')
        self.scute_swarm = ScuteSwarm()

        self.hydra_row = CreatureRow(self.hydra)
        self.creature_1_row = CreatureRow(self.creature_1)
        self.creature_2_row = CreatureRow(self.creature_2)
        self.creature_3_row = CreatureRow(self.creature_3)
        self.scute_row = ScuteRow(self.scute_swarm,)

        self.save_and_sync_buttons_row = SaveAndLoadButtonRow(self)

    def build(self):
        self.main_panel.add_widget(HeaderRow().row_layout)
        self.main_panel.add_widget(self.hydra_row.layout)
        self.main_panel.add_widget(self.creature_1_row.layout)
        self.main_panel.add_widget(self.creature_2_row.layout)
        self.main_panel.add_widget(self.creature_3_row.layout)
        self.main_panel.add_widget(self.scute_row.layout)
        self.main_panel.add_widget(self.save_and_sync_buttons_row.layout)

        return self.main_panel


if __name__ == '__main__':
    MainApp().run()