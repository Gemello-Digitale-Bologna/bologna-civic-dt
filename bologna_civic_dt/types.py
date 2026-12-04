"""The urban pack's types: element, cover and card types (the core's
schema has them as plain strings, see civic_engagement/domain.py), and the
felt-temperature field as served."""

from typing import Literal, get_args

from pydantic import BaseModel, Field

from civic_engagement.models.schema import FieldGrid

ElementType = Literal[
    "building", "tree", "bench", "water_feature", "path",
    "streetlight", "playground", "fitness_area", "pergola", "kiosk",
    "street", "crossing", "traffic_signal", "lane_divider",
    "shrub", "drinking_fountain", "splash_fountain",
]
CoverType = Literal[
    "paving", "lawn", "meadow", "wood", "water", "gravel", "permeable_paving",
    "grass_pavers", "stabilized_gravel", "playground_surface", "natural_playground_surface", "sport_surface",
]
CardType = Literal[
    "plant_tree", "plant_tree_row", "plant_grove", "plant_wild_wood", "plant_lawn", "plant_meadow",
    "add_green_pergola", "permeable_paving", "add_drinking_fountain", "add_splash_fountain", "new_path",
    "add_streetlight", "add_streetlight_path", "add_bench", "add_pergola", "add_kiosk",
    "add_playground", "add_fitness_area",
]
CardCategory = Literal["verde", "permeabilita", "acqua", "elementi_architettonici", "attrattivita"]

ELEMENT_TYPES = frozenset(get_args(ElementType))
COVER_TYPE_SET = frozenset(get_args(CoverType))


class ThermalFieldResponse(BaseModel):
    t: int
    date: str = Field(description="ISO date the field is computed for")
    scenario: str = Field(description="`current` (the team's scene), `as_is`, or the saved scenario's id")
    grid: FieldGrid
    hours: int = Field(description="Hourly layers, from 00:00 local time")
    data: str = Field(
        description="Felt temperature, base64 of one byte per cell: hour by hour, each hour row by row "
        "from the southern row, each row west to east. Byte b is offset + b * scale °C; nodata "
        "(outside the site, inside buildings) is 255."
    )
    scale: float
    offset: float
    nodata: int
    air_temperature_c: list[float] = Field(description="Per hour")
    mean_felt_c: list[float] = Field(description="Per hour, over the open space")
    heat_stress_pct: list[float] = Field(description="Per hour, over the open space")
    sunlit_pct: list[float] = Field(description="Per hour, over the open space")
