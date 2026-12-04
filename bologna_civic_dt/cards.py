"""The urban pack's intervention cards, by category (the frontend's
labels.ts has the categories' names and colours, in the palette's order).

Every parameter has a real default: no "unspecified" option. Cards stored
by earlier versions of the pack are brought up to date by `upgrade` (see
the core's DomainPack.upgrade_intervention).
"""

from typing import Any

from civic_engagement.models.schema import CardSpec

SPECIES = ["linden", "oak", "birch", "plane", "elm", "ginkgo", "horse_chestnut", "cypress", "pine"]
DEFAULT_SPECIES = "linden"


def _species() -> dict:
    return {
        "key": "species",
        "label": "Specie",
        "label_en": "Species",
        "type": "select",
        "default": DEFAULT_SPECIES,
        "options": SPECIES,
    }


def _spacing(default: float, low: float, high: float, label: str, label_en: str) -> dict:
    return {
        "key": "spacing", "label": label, "label_en": label_en,
        "type": "number", "default": default, "min": low, "max": high,
    }


def _canopy(default: float) -> dict:
    return {
        "key": "canopy_diameter",
        "label": "Diametro della chioma alla piantumazione (m)",
        "label_en": "Crown diameter at planting (m)",
        "type": "number",
        "default": default,
        "min": 0.5,
        "max": 3.0,
    }


def _pergola_size() -> dict:
    return {
        "key": "size", "label": "Dimensione", "label_en": "Size",
        "type": "select", "default": "medium", "options": ["small", "medium", "large"],
    }


GREEN = "verde"
SOIL = "permeabilita"
WATER = "acqua"
BUILT = "elementi_architettonici"
PUBLIC_SPACE = "attrattivita"

CARDS: list[CardSpec] = [
    # --- Alberi e infrastruttura verde ---------------------------------------
    CardSpec(
        card_type="plant_tree", label="Pianta un albero", label_en="Plant a tree",
        category=GREEN, placement_type="point", params=[_species(), _canopy(1.0)],
    ),
    CardSpec(
        card_type="plant_tree_row", label="Filare di alberi", label_en="Row of trees",
        category=GREEN, placement_type="polyline",
        params=[
            _species(),
            _spacing(8.0, 4.0, 15.0, "Distanza tra gli alberi (m)", "Distance between trees (m)"),
            _canopy(2.0),
        ],
    ),
    CardSpec(
        card_type="plant_grove", label="Area alberata", label_en="Wooded area",
        category=GREEN, placement_type="area",
        params=[_species(), _spacing(5.0, 3.0, 10.0, "Distanza tra gli alberi (m)", "Distance between trees (m)")],
    ),
    CardSpec(
        card_type="plant_wild_wood", label="Bosco ad evoluzione spontanea", label_en="Self-evolving woodland",
        category=GREEN, placement_type="area",
        params=[
            _spacing(3.0, 2.0, 5.0, "Distanza media tra le piante (m)", "Mean distance between plants (m)"),
        ],
    ),
    CardSpec(
        card_type="plant_lawn", label="Prato", label_en="Lawn",
        category=GREEN, placement_type="area", params=[],
    ),
    CardSpec(
        card_type="plant_meadow", label="Prato a sfalcio differenziato", label_en="Differentiated-mowing meadow",
        category=GREEN, placement_type="area", params=[],
    ),
    CardSpec(
        card_type="add_green_pergola", label="Pergola con verde rampicante", label_en="Pergola with climbing plants",
        category=GREEN, placement_type="point", params=[_pergola_size()],
    ),
    # --- Permeabilità del suolo ----------------------------------------------
    CardSpec(
        card_type="permeable_paving", label="Pavimentazione permeabile", label_en="Permeable paving",
        category=SOIL, placement_type="area",
        params=[
            {
                "key": "material",
                "label": "Materiale",
                "label_en": "Material",
                "type": "select",
                "default": "permeable_paving",
                "options": ["permeable_paving", "grass_pavers", "stabilized_gravel", "gravel"],
            },
        ],
    ),
    # --- Acqua e infrastruttura blu ------------------------------------------
    CardSpec(
        card_type="add_drinking_fountain", label="Fontanella", label_en="Drinking fountain",
        category=WATER, placement_type="point", params=[],
    ),
    CardSpec(
        card_type="add_splash_fountain", label="Fontana a raso", label_en="Ground-level fountain",
        category=WATER, placement_type="point",
        params=[
            {
                "key": "size", "label": "Dimensione", "label_en": "Size",
                "type": "select", "default": "medium", "options": ["small", "medium", "large"],
            },
        ],
    ),
    # --- Elementi architettonici ---------------------------------------------
    CardSpec(
        card_type="new_path", label="Nuovo percorso", label_en="New path",
        category=BUILT, placement_type="polyline",
        params=[
            {
                "key": "width", "label": "Larghezza (m)", "label_en": "Width (m)",
                "type": "number", "default": 2.0, "min": 0.5, "max": 6.0,
            },
            {
                "key": "material", "label": "Materiale", "label_en": "Material",
                "type": "select", "default": "gravel", "options": ["gravel", "permeable_paving", "wood"],
            },
        ],
    ),
    # --- Attrattività dello spazio pubblico ----------------------------------
    CardSpec(
        card_type="add_streetlight", label="Illuminazione", label_en="Lighting",
        category=PUBLIC_SPACE, placement_type="point", params=[],
    ),
    CardSpec(
        card_type="add_streetlight_path", label="Illuminazione lungo un percorso", label_en="Lighting along a path",
        category=PUBLIC_SPACE, placement_type="polyline",
        params=[_spacing(15.0, 8.0, 30.0, "Distanza tra i lampioni (m)", "Distance between streetlights (m)")],
    ),
    CardSpec(
        card_type="add_bench", label="Panchina", label_en="Bench",
        category=PUBLIC_SPACE, placement_type="point", params=[],
    ),
    CardSpec(
        card_type="add_pergola", label="Pergola / gazebo", label_en="Pergola / gazebo",
        category=PUBLIC_SPACE, placement_type="point",
        params=[
            _pergola_size(),
            {
                "key": "material", "label": "Materiale", "label_en": "Material",
                "type": "select", "default": "wood", "options": ["wood", "metal"],
            },
        ],
    ),
    CardSpec(
        card_type="add_kiosk", label="Chiosco / punto ristoro", label_en="Kiosk / refreshments",
        category=PUBLIC_SPACE, placement_type="point", params=[],
    ),
    CardSpec(
        card_type="add_playground", label="Area giochi bambini", label_en="Children's playground",
        category=PUBLIC_SPACE, placement_type="area",
        params=[
            {
                "key": "style", "label": "Tipo", "label_en": "Kind",
                "type": "select", "default": "plastic", "options": ["plastic", "natural"],
            },
        ],
    ),
    CardSpec(
        card_type="add_fitness_area", label="Area fitness / ritrovo giovani", label_en="Fitness / youth area",
        category=PUBLIC_SPACE, placement_type="area", params=[],
    ),
]


# --- Cards stored by earlier versions ----------------------------------------

# "Cambia copertura del suolo" (change_ground_cover), split by its cover.
_GROUND_COVER_CARDS = {
    "lawn": ("plant_lawn", {}),
    "meadow": ("plant_meadow", {}),
    "permeable_paving": ("permeable_paving", {"material": "permeable_paving"}),
    "gravel": ("permeable_paving", {"material": "gravel"}),
    # The "Bosco" cover was ground only; a wood is now the card's.
    "wood": ("plant_wild_wood", {"spacing": 3.0}),
}
# Parameters cards no longer have.
_DROPPED_PARAMS = {"add_playground": {"age_range"}, "add_fitness_area": {"target_age"}}


def upgrade(stored: dict[str, Any]) -> dict[str, Any]:
    """A card as an earlier version of the pack stored it, as this one has
    it (see the core's DomainPack.upgrade_intervention)."""
    card, params = stored.get("card_type"), dict(stored.get("params") or {})
    if card == "change_ground_cover":
        card, params = _GROUND_COVER_CARDS.get(params.get("cover_type", "meadow"), ("plant_meadow", {}))
    for key in _DROPPED_PARAMS.get(card, ()):
        params.pop(key, None)
    if card == "add_playground":
        params.setdefault("style", "plastic")
    if card == "add_pergola":
        params.setdefault("material", "wood")
    if params.get("species") == "unknown":
        params["species"] = DEFAULT_SPECIES
    return {**stored, "card_type": card, "params": params}
