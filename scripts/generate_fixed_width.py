
import random
from pathlib import Path
from faker import Faker

fake = Faker("en_IN")
random.seed(42)

project_path = Path(__file__).resolve().parent.parent

output_file = (
    project_path / "source_data" / "fixed_width" / "customer_records.txt"
)

output_file.parent.mkdir(parents=True, exist_ok=True)

with open(output_file, "w", encoding="utf-8") as file:

    for i in range(1, 1001):

        customer_id = str(300000 + i).ljust(10)
        first_name = fake.first_name().upper().ljust(15)[:15]
        city = fake.city().upper().ljust(20)[:20]
        state = fake.state().upper().ljust(20)[:20]

        record = customer_id + first_name + city + state

        file.write(record + "\n")

print("Independent fixed-width file generated!")
print("Total records: 1000")
print("Output:", output_file)
