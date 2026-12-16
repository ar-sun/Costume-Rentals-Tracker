from __future__ import annotations
from enum import Enum
# import pandas as pd

class Status(str, Enum):
    PULLED = "Pulled"
    TRIED_KEEP = "Tried On - Keep"
    TRIED_REJECT = "Tried On - Reject"
    IN_SHOW = "In Show"
    TO_RETURN = "To Return"
    RETURNED = "Returned"

class Alteration(str, Enum):
    NONE = "None"
    MIN = "Needs Minimum Alteration"
    MAX = "Needs Heavy Alteration"
    ALTERED = "Altered - Undo Later"
    RESTORED = "Restored"

class Costume:
    """
    Defines a Costume piece

    Attributes:
        tag: specific code given to piece based on actor name, rental name, and index
        rental_source: name of place or person borrowed from
        price: price of piece to rent
        location: where it's stored after being rented
        actor: who is wearing it
        character: what character(s) use it
        status: status of piece (pulled, tried, etc)
        alteration: state of alterations (if any)
        description: what it looks like
    """
    tag: str
    rental_source: str
    price: float
    location: str
    actor: str
    character: list[str]
    status: Status
    alteration: Alteration
    description: str

    def __init__(self, rental_source: str, actor: str, characters: list[str], description: str):
        """ Constructor for Costume
        Makes a Costume piece and generate a tag for it
        Also makes sure the price is 0, location is UNASSIGNED, and that it's automatically
            pulled and has no alterations needed

        Arguments:
            rental_source: where it comes from
            actor: who is assigned to wear it
            character: what characters it's used for that actor
            description: what it looks like

        """
        self.rental_source = rental_source.upper()
        self.tag = ""
        self.price = 0.0
        self.location = "UNASSIGNED"
        self.actor = actor.upper()
        self.character = [char.upper() for char in characters]
        self.status = Status.PULLED
        self.alteration = Alteration.NONE
        self.description = description

class Storage:
    """
    Specific area to store costumes
    Only really meant to check capacities in this class methods

    Attributes:
        name: what location is called
        location: where it is
        capacity: how many costumes can fit here
    """

    name: str
    location: str
    capacity: int

    def __init__(self, name: str, location: str, capacity: int):
        """ Constructor for Storage """
        self.name = name.upper()
        self.location = location.upper()
        self.capacity = capacity

class Catalog:
    """ Single source of truth for all costumes, ID generation, and storage location

    Attributes:
        show_name: what production it is
        storages: dict for name of storage assigned to Storage object
        items: dict for Costume tag assigned to Costume object (of all Costumes in Storage)
        actor_codes: assigns an actor's name to a specific 3-letter variation of their name
        actor_counter: assigns an index for each combo of rental and actor name used to avoid duplicates
    """

    show_name: str
    storages: dict[str, Storage]
    items: dict[str, Costume]
    actor_codes: dict[str, str]
    actor_counter: dict[str, int]

    def __init__(self, show_name: str):
        """ Constructor for Catalog
        Creates a catalog with default no storage no items except for
            the UNASSIGNED storage space

        Arguments:
            show_name: name of production
        """
        self.show_name = show_name
        self.storages = {"UNASSIGNED":Storage("UNASSIGNED", "UNASSIGNED", 1000)}
        self.items = {}
        self.actor_codes = {}
        self.actor_counter = {}

    def add_costume(self, costume: Costume):
        """ Generates a tag for the costume (if it doesn't exist)
                and adds a costume into self.items """

        if costume.actor not in self.actor_codes.keys():
            abbr = costume.actor[:3]
            count = 1

            while abbr in self.actor_codes.values():
                abbr = costume.actor[:3] + str(count)
                count += 1

            self.actor_codes[costume.actor] = abbr

        actor_code = self.actor_codes[costume.actor]

        if costume.tag == "":
            """ Returns a tag based on rental source an actor
                Though the indexing is specific to the actor regardless of the rental source(s)"""
            tag = costume.rental_source[:3] + "-" + actor_code

            """System to avoid duplicates
            """
            if actor_code not in self.actor_counter.keys():
                self.actor_counter[actor_code] = 1
            else:
                self.actor_counter[actor_code] += 1

            tag = tag + "-" + f"{self.actor_counter[actor_code]:02d}"

            costume.tag = tag

        self.items[costume.tag] = costume
        self.storages["UNASSIGNED"].capacity -= 1

    def move_costume(self, costume: Costume, location: str):
        """Adds capacity back to place costume is moving out of
            Subtracts from capacity of where costume is moving into
            Only works if the storage has capacity for adding in the item"""

        if location.upper() in self.storages.keys():
            if self.check_capacity(location.upper()) > 0:
                self.storages[costume.location].capacity += 1
                costume.location = location.upper()
                self.storages[location.upper()].capacity -= 1
            else:
                print(f"Storage {location} cannot store piece {costume.tag} because there is no space.")
        else:
            print(f"Storage {location} not found in Catalog")

    def add_storage(self, storage: Storage):
        """Makes a copy of a Storage to manipulate for capacity tracking in catalog"""
        if storage.name not in self.storages.keys():
            self.storages[storage.name] = Storage(storage.name, storage.location, storage.capacity)

    def check_capacity(self, storage: str) -> int:
        """
        Returns remaining capacity of a Storage

        Arguments:
            storage: name of a Storage object
        """
        return self.storages[storage.upper()].capacity

def main():
    show = Catalog("The Show")
    for name in ["Tom", "Tom", "Tommy", "Thomas"]:
        show.add_costume(Costume("Costume Central", name, ["Ensemble"], "Sample piece"))

    for name in ["Thomas", "Tommy"]:
        show.add_costume(Costume("Weekly Costumes", name, ["Ensemble"], "Sample piece"))

    for name in ["Tom", "Tommy"]:
        show.add_costume(Costume("Collective Costumes", name, ["Ensemble"], "Sample piece"))

    show.add_costume(Costume("Weekly Costumes", "Tommy", ["Ensemble"], "Sample piece"))

    print(list(show.items.keys()))

if __name__ == "__main__":
    main()
