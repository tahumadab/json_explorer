import sys
import json

if len(sys.argv) < 2:
    print("This command requires a json file path as an argument")
    sys.exit(1)

file_path = sys.argv[1]

try:
    with open(file_path, "r") as json_file:
        data = json.load(json_file)
except:
    print(f"Invalid json file {file_path}")
    sys.exit(1)


from lib import position, get_position_string, cd, print_keys, print_value, get_item_with_position, quit

commands = {
    "cd": cd,
    "k": print_keys,
    "keys": print_keys,
    "ls": print_keys,
    "v": print_value,
    "value": print_value,
    "q": quit,
    "quit": quit
}

while True:
    raw_command = input(f"/{get_position_string()} > ").split(" ", 1)
    c = raw_command[0]
    a = "" if len(raw_command) == 1 else raw_command[1]
    if c in commands.keys():
        commands[c](get_item_with_position(data, position), a)
    else:
        print(f"No command '{c}'")
