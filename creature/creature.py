class Creature:
    def __init__(self,
                 name: str,
                 base_power: int = 1,
                 displayed_power: int = 1,
                 counters: int = 0
                 ):
        self.name = name
        self.base_power = base_power
        self.global_power_boost = 0
        self.displayed_power = displayed_power if displayed_power is not None else self.power
        self.counters = counters
        self.fields_to_text()

    def fields_to_text(self):
        self.base_power = str(self.base_power)
        self.displayed_power = str(self.displayed_power)
        self.counters = str(self.counters)

    def fields_from_text(self):
        self.base_power = int(self.base_power)
        self.displayed_power = int(self.displayed_power)
        self.counters = int(self.counters)

    def double_counters(self):
        self.fields_from_text()
        new_counters = self.counters
        self.counters += new_counters
        self.displayed_power += new_counters
        self.fields_to_text()

    def add_counters(self, amount: int):
        self.fields_from_text()
        self.counters += amount
        self.displayed_power += amount
        self.fields_to_text()

    def remove_counters(self, amount: int):
        self.fields_from_text()
        self.counters = self.counters
        self.counters = max(0, self.counters - amount)
        self.displayed_power -= amount
        self.fields_to_text()

    def increase_power(self, amount: int):
        self.fields_from_text()
        self.displayed_power += amount
        self.fields_to_text()

    def double_power(self):
        #Power increases apply in order of application
        #e.g. 2 counters -> 2 power
        # then double power -> 4 power + 2 counters = 6 displayed power
        self.fields_from_text()
        self.displayed_power *= 2
        self.fields_to_text()

    def reset_power(self):
        self.fields_from_text()
        self.displayed_power = self.base_power + self.global_power_boost + self.counters
        self.fields_to_text()
