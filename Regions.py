from typing import NamedTuple, Callable, List, Dict, Optional
from BaseClasses import CollectionState


class PlokRegionData(NamedTuple):
    connecting_regions: List[str] = []
    base_region: Optional[str] = None

region_data_table: Dict[str, PlokRegionData] = {
    "Menu": PlokRegionData(["Cotton Island"]),
    "Cotton Island": PlokRegionData(["Akrillic", "Beach", "Bridge", "Columns", "Log Falls", 
                                     "Rickety Bridge", "Crazy Cradles", "Blind Leap", "CI Bobbins Bros"]),
    "Akrillic": PlokRegionData(["Legacy Island", "Akrillic Cave",
        "Garlen Beach","Sleepy Dale",
        "Plok Town","Penkinos","Venge Thicket","Dreamy Cove",]),
    "Akrillic Cave": PlokRegionData(["Flea Pit",
        "Creepy Forest","Womack Spider","Creepy Crag","Gohome Cavern","Crashing Rocks","Rockyfella"]),
    "Legacy Island": PlokRegionData([
        "Mace Cove", "Fools Gap", "Zig Zag", "Sponge Rock", "Swifty Peaks", "Log Trail", "Crouch Hill", "LI Bobbins Bros"
    ]),
    "Flea Pit": PlokRegionData(["Cycling Clever","Road Hogging","High Flying",
                                "Easy Riding","In A Spin","Real Rumblings","Silent Running", "Flea Queen"]),

    # Cotton Island
    "Beach": PlokRegionData([], base_region="Cotton Island"),
    "Bridge": PlokRegionData([], base_region="Cotton Island"),
    "Columns": PlokRegionData([], base_region="Cotton Island"),
    "Log Falls": PlokRegionData([], base_region="Cotton Island"),
    "Rickety Bridge": PlokRegionData([], base_region="Cotton Island"),
    "Crazy Cradles": PlokRegionData([], base_region="Cotton Island"),
    "Blind Leap": PlokRegionData([], base_region="Cotton Island"),
    "CI Bobbins Bros": PlokRegionData([], base_region="Cotton Island"),

    # Legacy Island
    "Mace Cove": PlokRegionData([], base_region="Legacy Island"),
    "Fools Gap": PlokRegionData([], base_region="Legacy Island"),
    "Zig Zag": PlokRegionData([], base_region="Legacy Island"),
    "Sponge Rock": PlokRegionData([], base_region="Legacy Island"),
    "Swifty Peaks": PlokRegionData([], base_region="Legacy Island"),
    "Log Trail": PlokRegionData([], base_region="Legacy Island"),
    "Crouch Hill": PlokRegionData([], base_region="Legacy Island"),
    "LI Bobbins Bros": PlokRegionData([], base_region="Legacy Island"),

    # Akrillic
    "Garlen Beach": PlokRegionData([], base_region="Akrillic"),
    "Sleepy Dale": PlokRegionData([], base_region="Akrillic"),
    "Plok Town": PlokRegionData([], base_region="Akrillic"),
    "Penkinos": PlokRegionData([], base_region="Akrillic"),
    "Venge Thicket": PlokRegionData([], base_region="Akrillic"),
    "Dreamy Cove": PlokRegionData([], base_region="Akrillic"),

    "Creepy Forest": PlokRegionData([], base_region="Akrillic Cave"),
    "Womack Spider": PlokRegionData([], base_region="Akrillic Cave"),
    "Creepy Crag": PlokRegionData([], base_region="Akrillic Cave"),
    "Gohome Cavern": PlokRegionData([], base_region="Akrillic Cave"),
    "Crashing Rocks": PlokRegionData([], base_region="Akrillic Cave"),
    "Rockyfella": PlokRegionData([], base_region="Akrillic Cave"),

    # Flea Pit
    "Cycling Clever": PlokRegionData([], base_region="Flea Pit"),
    "Road Hogging": PlokRegionData([], base_region="Flea Pit"),
    "High Flying": PlokRegionData([], base_region="Flea Pit"),
    "Easy Riding": PlokRegionData([], base_region="Flea Pit"),
    "In A Spin": PlokRegionData([], base_region="Flea Pit"),
    "Real Rumblings": PlokRegionData([], base_region="Flea Pit"),
    "Silent Running": PlokRegionData([], base_region="Flea Pit"),
    "Flea Queen": PlokRegionData([], base_region="Flea Pit"),
}


def get_exit(region, exit_name):
    for exit in region.exits:
        if exit.connected_region.name == exit_name:
            return exit
