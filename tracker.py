from .Regions import region_data_table
from .Locations import location_data_table
from .Items import item_data_table
import logging
#from .Rules import get_location_rules
logger = logging.getLogger("Tracker")

class trackerstate:
    def has(item, count=1):
        if count > 1:
            return f"{item}:{count}"
        else:
            return item
        

region_rules = {
    "Cotton Island -> Akrillic":
        lambda state: [ f"{state.has("Plok Flag")}, {state.has("Spin Jump")}, {state.has("HealthUp")}",f"{state.has("Progressive Area Unplok")}, {state.has("Spin Jump")}, {state.has("HealthUp")}"],
    "Akrillic -> Legacy Island":
        lambda state: [ f"{state.has("Grandpappy journal")}, {state.has("HealthUp",2)}"],
    "Akrillic -> Akrillic Cave":
        lambda state: [ f"{state.has("Flashlight")}, {state.has("HealthUp", 4)}",f"{state.has("Progressive Area Unplok", 2)}, {state.has("HealthUp", 4)}"],
    "Akrillic Cave -> Flea Pit":
        lambda state: [ f"{state.has("Flea Pit Rope")}, {state.has("Spin Jump")}, {state.has("HealthUp", 5)}",f"{state.has("Progressive Area Unplok", 3)}, {state.has("Spin Jump")}, {state.has("HealthUp", 5)}"],
    
    "Akrillic -> Sleepy Dale":
        lambda state: [ f"{state.has("Limb", 3)}"],

    "Akrillic -> Venge Thicket":
        lambda state: [ f"{state.has("Limb", 2)}"],

    "Akrillic Cave -> Creepy Crag":
        lambda state: [ f"{state.has("Limb", 3)}"],
    "Akrillic Cave -> Gohome Cavern":
        lambda state: [ f"{state.has("Limb", 3)}"],

    "Flea Pit -> Cycling Clever":
        lambda state: [ f"{state.has("Unicycle")}"],
    "Flea Pit -> Road Hogging":
        lambda state: [ f"{state.has("Car")}"],
    "Flea Pit -> High Flying":
        lambda state: [ f"{state.has("Jet Booster")}"],
    "Flea Pit -> Easy Riding":
        lambda state: [ f"{state.has("Motorcycle")}"],
    "Flea Pit -> In A Spin":
        lambda state: [ f"{state.has("Helicopter")}"],
    "Flea Pit -> Real Rumblings":
        lambda state: [ f"{state.has("Tank")}"],
    "Flea Pit -> Silent Running":
        lambda state: [ f"{state.has("UFO")}"],
}

location_rules = {
    "CI - Log Falls Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Log Falls Fruit": 
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Log Falls Squire Gift":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Rickety Bridge Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Rickety Bridge Fruit":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Crazy Cradles Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Blind Leap Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Blind Leap Spire Fruit":
        lambda state: [f"{state.has("Spin Jump")}"],
    "CI - Beach Warp":
        lambda state: [f"{state.has("Helicopter")},{state.has("HealthUp")}"],
    "CI - Columns Warp":
        lambda state: [f"{state.has("Motorcycle")}"],
    "CI - Rickety Bridge Warp":
        lambda state: [f"{state.has("Jet Booster")},{state.has("Spin Jump")}"],
    "CI - Blind Leap Warp":
        lambda state: [f"{state.has("Unicycle")}"],
    "CI - Bobbin Bros Clear":
        lambda state: [f"{state.has("Limb")},[{state.has("HealthUp", 2)}]"],

    "LI - Fools Gap Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "LI - Zig Zag Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "LI - Zig Zag Fruit":
        lambda state: [f"{state.has("Spin Jump")}"],
    "LI - Sponge Rock Clear":
        lambda state: [f"{state.has("Spin Jump")}",f"{state.has("HealthUp", 2)}"],
    "LI - Sponge Rocks Fruit":
        lambda state: [f"{state.has("Spin Jump")}",f"{state.has("HealthUp", 2)}"],
    "LI - Swifty Peaks Fruit":
        lambda state: [f"{state.has("HealthUp")}",f"{state.has("Spin Jump")}"],
    "LI - Swifty Peaks Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "LI - Crouch Hill Fruit":
        lambda state: [f"{state.has("Spin Jump")}"],
    "LI - Crouch Hill Clear":
        lambda state: [f"{state.has("Spin Jump")}"],
    "LI - Bobbin Bros Clear":
        lambda state: [f"{state.has("HealthUp", 5)},{state.has("Limb")}"],




    "AK - Penkinos Clear":
        lambda state: [f"{state.has("Limb")}"],
    "AK - Dreamy Cove Warp":
        lambda state: [f"{state.has("Unicycle")},{state.has("Fireman Costume")}"],
    "AK - Womack Spider Clear":
        lambda state: [f"{state.has("Limb")}"],
    "AK - Crashing Rocks Warp":
        lambda state: [f"{state.has("Motorcycle")}"],
    "AK - Rockyfella Clear":
        lambda state: [f"{state.has("Limb")}"],
}

stage_coords = {
    "Beach":["Cotton Island",275, 135],
    "Bridge":["Cotton Island",225, 125],
    "Columns":["Cotton Island",210, 75],
    "Log Falls":["Cotton Island",145, 90],
    "Rickety Bridge":["Cotton Island",95, 105],
    "Crazy Cradles":["Cotton Island",160, 125],
    "Blind Leap":["Cotton Island",195, 150],
    "CI Bobbins Bros":["Cotton Island",130, 180],

    "Garlen Beach":["Akrillic",75, 135],
    "Sleepy Dale":["Akrillic",105, 75],
    "Ploks House":["Akrillic",165, 95],

    "Mace Cove":["Legacy Island",135, 125],
    "Fools Gap":["Legacy Island",90, 110],
    "Zig Zag":["Legacy Island",90, 60],
    "Sponge Rock":["Legacy Island",135, 45],
    "Swifty Peaks":["Legacy Island",185, 65],
    "Log Trail":["Legacy Island",235, 65],
    "Crouch Hill":["Legacy Island",265, 125],
    "LI Bobbins Bros":["Legacy Island",200, 110],

    "Plok Town":["Akrillic",215, 90],
    "Penkinos":["Akrillic",295, 75],
    "Venge Thicket":["Akrillic",265, 120],
    "Dreamy Cove":["Akrillic",170, 150],
    "Creepy Forest":["Akrillic",235, 150],
    "Womack Spider":["Akrillic",315, 115],
    "Creepy Crag":["Akrillic",345, 155],
    "Gohome Cavern":["Akrillic",395, 135],
    "Crashing Rocks":["Akrillic",455, 135],
    "Rockyfella":["Akrillic",410, 180],

    "Cycling Clever":["Flea Pit",160, 95],
    "Road Hogging":["Flea Pit",245, 80],
    "High Flying":["Flea Pit",305, 95],
    "Easy Riding":["Flea Pit",355, 130],
    "In A Spin":["Flea Pit",335, 165],
    "Real Rumblings":["Flea Pit",255, 160],
    "Silent Running":["Flea Pit",190, 175],
    "Flea Queen":["Flea Pit",115, 185],
}

def parse_region_rules():
    region_access = {}
    for connection, rules in region_rules.items():
        src_region, dest_region = connection.split(" -> ")
        region_access[dest_region] = []
        rule_list = rules(trackerstate)
        for rule in rule_list:
            if "HealthUp" in rule:
                rule_split = rule.split(" ")
                for rule_piece in rule_split:
                    if "HealthUp" in rule_piece:
                        hp_idx = rule_split.index(rule_piece)
                rule_split[hp_idx] = f"[{rule_split[hp_idx]}]"
                rule = " ".join(rule_split)
            region_access[dest_region].append(f"@{src_region}, {rule}")
    return region_access

def gen_item_json():
    item_json = []
    for item, data in item_data_table.items():
        entry_data = {}
        entry_data["name"] = item
        entry_data["type"] = "toggle"
        entry_data["img"] = f"images/items/{item.replace(" ","").lower()}.png"
        entry_data["codes"] = item
        item_json.append(entry_data)
    return item_json

def gen_item_mapping():
    for item, data in item_data_table.items():
        if data.code:
            logger.warning(f"[{hex(data.code)}] = {"{{"} '{item}' {"}}"}")

def gen_location_mapping():
    for location, data in location_data_table.items():
        if data.address:
            logger.warning(f"[{hex(data.address)}] = {"{{"} '@{data.region}/{location}' {"}}"}")

def group_locations():
    region_groups = {}
    for region,data in region_data_table.items():
        region_groups[region] = []
    for location, data in location_data_table.items():
        region_groups[data.region].append(location)
    return region_groups


def populate_location_json():
    location_json = []
    #gen_item_mapping()
    #gen_location_mapping()
    #gen_location_mapping()
    region_groups = group_locations()
    region_access = parse_region_rules()
    #logger.warning(f"region_groups: {region_groups}")
    for region, data in region_data_table.items():
        entry_data = {}
        entry_data["name"] = region
        if region in region_access:
            entry_data["access_rules"] = []
            #region_rule_data = region_access[region]
            for rule in region_access[region]:
                entry_data["access_rules"].append(rule)
        else:
            if region_data_table[region].base_region:
                entry_data["access_rules"] = [f"@{region_data_table[region].base_region}"]
        if region in stage_coords:
            stage_data = stage_coords[region]
            entry_data["map_locations"] = [{"map": stage_data[0], "x": stage_data[1], "y": stage_data[2]}]
            entry_data["sections"] = []
            if region in region_groups:
                for location in region_groups[region]:
                    section_data = {}
                    loc_data = location_data_table[location]
                    loc_type = loc_data.loc_type.lower()
                    
                    if loc_type != "flea":
                        section_data["name"] = location
                        section_data["item_count"] = 1
                        section_data["item_count"] = 1
                    else:
                        if loc_data.last_flea:
                            location_split = location.split(" ")
                            flea_name = " ".join(location_split[:-1])
                            section_data["name"] = flea_name

                            flea_count = location_split[-1]
                            section_data["item_count"] = flea_count
                            section_data["visibility_rules"] = ["Fleasanity"]
                        else:
                            continue
                    if loc_type == "boss":
                        match location.split(" ")[2]:
                            case "Bobbins":
                                pass
                            case "Penkinos":
                                loc_type = "penkinos"
                            case "Womack":
                                loc_type = "womackspider"
                            case "Rockyfella":
                                loc_type = "rockyfella"
                    section_data["chest_unopened_img"] = f"images/chest/{loc_type}closed.png"
                    section_data["chest_opened_img"] = f"images/chest/{loc_type}open.png"
                    if location in location_rules:
                        location_rule = location_rules[location]
                        loc_rule = location_rule(trackerstate)
                        section_data["access_rules"] = loc_rule
                    entry_data["sections"].append(section_data)
        else:
            pass
        location_json.append(entry_data)
    return location_json