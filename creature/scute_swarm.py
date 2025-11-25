class ScuteSwarm:
    def __init__(self):
        self.count = 1
        self.new_scutes = 1
        self.old_scutes = 0
        self.fields_to_text()
        
    def fields_to_text(self):
        self.count = str(self.count)
        self.new_scutes = str(self.new_scutes)
        self.old_scutes = str(self.old_scutes)
    
    def fields_from_text(self):
        self.count = int(self.count)
        self.new_scutes = int(self.new_scutes)
        self.old_scutes = int(self.old_scutes)

    def add_scutes(self):
        self.fields_from_text()
        self.new_scutes += self.count
        self.count *= 2
        self.fields_to_text()

    def hasten_scutes(self):
        self.fields_from_text()
        self.old_scutes += self.new_scutes
        self.new_scutes = 0
        self.fields_to_text()

    def update_count(self):
        self.fields_from_text()
        self.count = self.new_scutes + self.old_scutes
        self.fields_to_text()
