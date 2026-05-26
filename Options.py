from typing import Dict
from dataclasses import dataclass
from Options import Choice, Range, OptionGroup, Option, Toggle, StartInventoryPool, PerGameCommonOptions, DeathLink, DefaultOnToggle

class Fleasanity(Toggle):
    """Adds killing fleas as extra checks"""
    
class RandomMusic(Toggle):
    display_name = "Randomize Music"

class RandomAtkSFX(Toggle):
    display_name= "Random Limb Attack Sound"

class QueenItems(Range):
    """Number of Mcguffin items required to reach the Flea Queen"""
    display_name = "Required Queen Items"
    range_start = 4
    range_end = 13
    default = 10

class StageProgression(DefaultOnToggle):
    """When enabled will combined all the stage progression items into 4 'Progressive Unplok' items."""
    display_name = "Progressive Unplok"

class StartingLives(Range):
    display_name = "Starting Lives"
    range_start = 1
    range_end = 9
    default = 3

class RandomColor(Toggle):
    """Randomizes colors"""

plok_option_groups = [
    OptionGroup("Gameplay Options", [
        Fleasanity,
        QueenItems,
        StartingLives,
        StageProgression,
        DeathLink,
    ]),
    OptionGroup("Gameplay Options", [
        RandomMusic,
        RandomAtkSFX,
        RandomColor,
    ]),
]

@dataclass
class PlokOptions(PerGameCommonOptions):
    fleasanity: Fleasanity
    queen_items: QueenItems
    random_music: RandomMusic
    random_limbsfx: RandomAtkSFX
    random_color: RandomColor
    start_lives: StartingLives
    single_item_stage_progression: StageProgression
    death_link: DeathLink