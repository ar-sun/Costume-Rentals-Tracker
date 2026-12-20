from pathlib import Path
from costume_manager import Catalog, Storage

if __name__ == "__main__":
    example_show = Catalog("Example Show")
    example_show.add_storage(Storage("Closet", "under the stairs", 5))

    print(f"Remaining Closet Capacity: {example_show.check_capacity('Closet')}")

    input_csv_path = Path(__file__).resolve().parent / "sample_costumes.csv"

    example_show.load_from_csv(input_csv_path)

    print(f"Remaining Closet Capacity: {example_show.check_capacity('Closet')}")

    example_show.update_Status("COS-TOM-02", "IN SHOW")
    example_show.update_Alteration("REN-TOM1-02", "NEEDS MIN ALTER")
    example_show.move_costume("REN-TOM1-02", "CLOSET")

    print(f"Remaining Closet Capacity: {example_show.check_capacity('Closet')}")

    output_csv_path = Path(__file__).resolve().parent / "sample_costumes_output.csv"
    example_show.export_to_csv(output_csv_path)
