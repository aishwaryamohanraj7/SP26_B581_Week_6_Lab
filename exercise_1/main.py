import hl7                         # Import the python-hl7 library for parsing HL7 messages
from pathlib import Path           # Import Path to handle file paths in a clean, cross-platform way

# Define the path to the "data" directory relative to the current working directory
data_dir = Path(__file__).parent / "data"

# Open the HL7 message file and read its contents
with open(data_dir / "message.txt", "r") as file:
    hl7_message = file.read().strip()  # Read and remove any leading/trailing whitespace

# Replace newline characters with carriage return, as HL7 segments are separated by '\r'
hl7_message = hl7_message.replace('\n', '\r')

# Parse the HL7 message into a structured object
parsed = hl7.parse(hl7_message)

# Extract the PID (Patient Identification) segment
pid = parsed.segment('PID')

# Extract patient name from PID-5 field: [LastName, FirstName, MiddleName, ...]
name_field = pid[5][0]
last_name = name_field[0]          # Last name: PID-5.1
first_name = name_field[1]         # First name: PID-5.2

# Extract gender from PID-8
gender = pid[8][0]                 # Gender: PID-8



# DOB (PID-7)
dob = pid[7][0]

# Address (PID-11)
address_field = pid[11][0]
street = address_field[0]
city = address_field[2]
state = address_field[3]
zip_code = address_field[4]

# Phone (PID-13)
phone = pid[13][0]


# Print Output
print(f"Name: {first_name} {last_name}")
print(f"DOB: {dob}")
print(f"Gender: {gender}")
print(f"Address: {street}, {city}, {state} {zip_code}")
print(f"Phone: {phone}")
