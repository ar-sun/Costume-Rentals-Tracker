# Costume Rentals Tracker (Work in Progress)
An object-oriented Python tool meant to help sort csv files tracking costume rentals, alterations, fittings, and returns and organize them to easily tag and filter by actor, character, alterations/fittings needed, etc.

## Features
* **Costume Class and Enum State Machines**: Tracks `Costume` objects based on rental source, price, actor name, character name, location stored, fitting status, alteration status, and brief description of piece. Uses Enum types for `Status` and `Alteration` to note anything that needs to be altered, tried on, returned, etc.
* **Collision-Free Tag System**: Assigns a unique tag to each `Costume` in Catalog `add_costume` function based on rental source, actor name, and index (what number piece it is for the actor in the catalog). Maintains sequential actor tags to avoid the same abbreviations for different names to create unique keys.
  * **Example Set-Up**
    * Given this information in its specific order:
      * 2 `Costume` objects from "Central Costume" and 1 from "Costume Weekly" for actor Tom
      * 1 `Costume` from "Central Costume" and 2 from "Costume Weekly" for actor Tommy
    * The output would be:
      * Tom's `Costume` from "Costume Weekly" would be tagged *COS-TOM-03* for source: "Costume Weekly", actor: "Tom", index: 3rd Item in his inventory
      * Tommy's `Costume` from "Central Costume" would be tagged *CEN-TOM1-01* for source: "Central Costume", actor: "Tommy", index: 1st item in his inventory
* **Storage and Catalog Classes**: `Storage` noting various locations in the theatre where costumes are being stored, and `Catalog` as a single-source of truth object that stores all items rented as well as all storages to manage storage capacities, tag generation, and item inventory.
* **Dictionary-Backed Catalog Search**: `Catalog` storing each `Costume` in a dictionary according to its unique tag to create fast searches for particular Costumes based on their attributes.
* **Capacity Check and Guardrails**: Implementing capacity checks in `move_costume` method with the function `check_capacity` to make sure `Costume` objects are not assigned to locations that already have full capacity, and therefore cannot fit any more items.
* **Standard Library**: Utilizes standard Python libraries `__future__`, `enum`, `csv`, and `pathlib`, while planning on integrating `pandas` for the future.
* **CSV File Ingestion**: Imports costume rental spreadsheets directly into `Catalog` using `load_from_csv()`, automatically parsing headers, assigning unique tags to each `Costume`, updating Status and Alteration, and placing items into their locations.

## Project Structure
```text
├── main.py               # Entry-point script demonstrating CSV file integration and Storage capacity checks
├── costume_manager.py    # Core OOP classes (Costume, Storage, Catalog, Status, Alteration)
├── sample_costumes.csv   # Sample dataset for testing
├── LICENSE
└── README.md
```

## How to Run
1. Make sure you have **Python 3.10+** installed on your computer (no external libraries required).
2. Download or clone this repository to your machine.
3. Open your terminal in the project folder and run:
   ```bash
   python main.py
   ```

## Sample Output
```text
Remaining Closet Capacity: 5
Costume (tag = COS-TOM-01)
source = COSTUMES WEEKLY
price = 0.0
location = CLOSET
actor = TOM
character = ['ENSEMBLE']
status = Status.PULLED
alteration = Alteration.NONE
description = shirt

...
Remaining Closet Capacity: 2
```

## Future Plans
### Short-Term Improvements
- [x] Update tag system to index items based on actors' clothing in entire catalog, instead of just actors' clothing from a specific rental source (unique tagging based on actor only, regardless of rental source).
- [x] Implement `Costume` finder in `Catalog` based on its unique tag
- [x] Update `Costume` fitting and alteration status after giving a new status label and a tag
- [ ] Creating a `Return` function in `Catalog` to account for costumes that didn't fit, noting that they cannot be returned if they were altered and not restored to the original yet
- [ ] Update `move_costume` method in `Catalog` to take a costume tag and not a `Costume` object

### Future Features
- [x] Input CSV files of costumes and generate tags and sort them into the `Catalog`
- [ ] Output CSV files based on recommendations like future return list, alterations, fittings agenda
- [ ] Sync (if possible) with rental company to look for discrepancies in objects sourced, returned, and pricing
- [ ] Replace the CSV module in Python with pandas
