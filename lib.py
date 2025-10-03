import sys

position = []

def get_item_with_position(dictionary : dict, position : list[str | int]) -> any:
    res = dictionary
    for key in position:
        if isinstance(res, list):
            key = int(key)

        res = res[key]
    
    return res


def get_position_string():
    return "/".join(position)


def cd(dictionary: dict, key : str):
    if key == "..":
        position.pop()
        return

    if isinstance(dictionary, dict) and key in dictionary:
        position.append(key)
    
    elif isinstance(dictionary, list):
        try:
            n_key = int(key)
        except:
            print(f"Array key must be an integer, '{key}' is not valid")
            return
        
        if n_key >= 0 and n_key < len(dictionary):
            position.append(key)
        
        else:
            print(f"Array key must be in range 0 - {len(dictionary) - 1}. Not '{key}'")

    else:
        print("Key is not valid for the current object")


def print_keys(value : dict | list, arg : str):
    if isinstance(value, dict):
        for k in value.keys():
            print(f"\"{k}\" - {type(value[k]).__name__}")
    
    elif isinstance(value, list):
        print(f"Array of length {len(value)}")
    
    else:
        print(f"Value of type {type(value).__name__} has no keys")


def print_value(value : dict | list, key : str | int):
    try:
        print(f"{value[key]}")
    
    except:
        print(f"{key} key is not valid for this object")

def quit(valuev: dict, arg : str ):
    sys.exit(0)