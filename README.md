# Costume Rentals Tracker
An object-oriented Python inventory and logistics engine for theatrical productions that ingests costume rental manifests, generates collision-free tags, enforces storage capacity limits, and exports updated fitting, alteration, and return schedules.

## The Problem
Having worked as a costume lead, coordinator, and shop volunteer across both live productions and rental houses, I’ve seen firsthand that one of the biggest operational bottlenecks is inconsistent item tagging. Because productions handle hundreds of visually similar garments—and every piece moves through a multi-stage lifecycle (pulling, fitting, alterations, show run, and return)—items easily get misplaced or misallocated.

I built **Costume Rentals Tracker** to give productions without dedicated costume archives or permanent storage a lightweight, collision-free system to assign tags, track item states, and enforce rack capacity limits from initial pull through final return.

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
* **Dictionary-Backed Tag Search**: Finds `Costume` when given tag in `Catalog.items` dictionary via `find_costume()`
* **Capacity Check and Guardrails**: Implementing capacity checks in `move_costume` method with the function `check_capacity` to make sure `Costume` objects are not assigned to `Storage` locations that already have full capacity.
* **CSV Ingestion & Export**: Imports and exports costume rental spreadsheets directly into `Catalog`
  * `load_from_csv()`: using `csv.DictReader` to parse headers, assign unique tags to each `Costume`, and update Status, Alteration, and location attributes
  * `export_to_csv`: using `csv.DictWriter` and `Costume.to_csv_dict` to export all or a filtered list of items from `Catalog` into spreadsheets with matching headers to `load_from_csv`
* **Standard Library**: Utilizes standard Python libraries `__future__`, `enum`, `csv`, and `pathlib`, while planning on integrating `pandas` for the future.

## Project Structure
```text
├── main.py                      # Entry-point script demonstrating CSV file integration and Storage capacity checks
├── costume_manager.py           # Core OOP classes (Costume, Storage, Catalog, Status, Alteration)
├── sample_costumes.csv          # Sample dataset for testing
├── sample_costumes_output.csv   # Sample CSV file output generated after status, alteration, and location updates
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
Remaining Closet Capacity: 2
Remaining Closet Capacity: 1
Exported catalog to sample_costumes_output.csv successfully.
```
See the full generated spreadsheet in [sample_costumes_output.csv](./sample_costumes_output.csv).

## Future Plans
### Short-Term Improvements
- [ ] Add `return_costume` validation to block returns on items that have been altered and not yet restored
- [ ] Implement `Catalog` filter methods by `Costume` attributes (actor, character, location, etc.) to generate CSV agendas
- [ ] Check if tag already exists when `Costume` objects in `load_from_csv`

### Future Features
- [ ] Compare with rental company Catalog to look for discrepancies in objects sourced, returned, and pricing
- [ ] Replace the CSV module in Python with pandas
- [ ] Conduct beta deployment and user testing with live theatrical productions to validate fitting, alteration, and return workflows.
- [ ] Prototype physical tagging alternatives (CAD/sticky labels) to link physical garments directly to generated catalog codes without hand-sewing labels.
