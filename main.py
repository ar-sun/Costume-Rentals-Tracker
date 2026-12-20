from pathlib import Path
from costume_manager import Catalog, Storage

if __name__ == "__main__":
    example_show = Catalog("Example Show")
    example_show.add_storage(Storage("Closet", "under the stairs", 5))
    print(f"Remaining Closet Capacity: {example_show.check_capacity('Closet')}")


    csv_path = Path(__file__).resolve().parent / "sample_costumes.csv"

    example_show.load_from_csv(csv_path)

    for costume in example_show.items.values():
        print(costume)

    print(f"Remaining Closet Capacity: {example_show.check_capacity('Closet')}")
