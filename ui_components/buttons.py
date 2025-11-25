from functools import partial
from typing import Dict

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout

from creature.creature import Creature


def double_counters_button(creature: Creature):
    creature.double_counters()


def add_counters_button(creature: Creature, amount: int = 1):
    creature.add_counters(amount)


def remove_counters_button(creature: Creature, amount: int = 1):
    creature.remove_counters(amount)


def increase_power_button(creature: Creature, amount: int = 1):
    creature.increase_power(amount)


def double_power_button(creature: Creature):
    creature.double_power()

    
def reset_power_button(creature: Creature):
    creature.reset_power()
