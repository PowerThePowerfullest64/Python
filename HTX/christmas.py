from time import time, sleep
from random import randint

class Christmas:
    def __init__(self):
        self.time = time
        self.sleep = sleep
        
        self.online: bool = False
        self.people = ["John Pork", "Tung Tung Tung Sahur", "Astolfo", "Charlie Kirk"]

    def start(self):
        print("CHRISTMAS ONLINE!")
        self.online = True

    # define the opening of presents
    def open_presents(self):
        # how many presents there are to open
        present_count = randint(1, 10)
        for _ in range(present_count):
            # who is the present from?
            present_from = self.people[randint(0, len(self.people)-1)]
            # who is the present to?
            present_to = self.people[randint(0, len(self.people)-1)]
            print(f"{present_to} says thank for the present from {present_from}")

    def eat_risengrød(self):
        print(f"{", ".join(self.people)} all eat risengrød happily!")

    def celebrate(self):
        if self.online:
            self.eat_risengrød()
            self.open_presents()

    def sleep_8_hours(self):
        self.sleep(8 * 60 * 60)

# make christmas class!
christmas = Christmas()
# Declare påske time!
påske_time = christmas.time() + 8121600 # sekunder

# START THE CHRISTMAS!
christmas.start()

while christmas.time() < påske_time:
    christmas.celebrate()
    christmas.sleep_8_hours()

