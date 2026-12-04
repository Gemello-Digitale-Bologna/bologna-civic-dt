"""The card catalogue: every card evaluates, defaults are real, cards stored
by earlier versions load as today's, and the new cards do what they say."""

import math

import geopandas as gpd
import numpy as np
import pytest
from shapely.geometry import LineString, Point, box, mapping

from bologna_civic_dt.cards import CARDS, DEFAULT_SPECIES, upgrade
from bologna_civic_dt.layout import build_layout
from bologna_civic_dt.parameters import GROVE_CROWN_PER_SPACING, WILD_WOOD_CROWN_PER_SPACING, WILD_WOOD_SPECIES
from civic_engagement import scene
from civic_engagement.config import PROJECTED_CRS, WGS84_CRS
from civic_engagement.geo_utils import to_projected
from civic_engagement.models.schema import Intervention

CREATED = "2026-12-03T00:00:00+00:00"


def _geometry(kind: str, size_m: float = 20.0, dx: float = 0.0, dy: float = 0.0) -> dict:
    c = to_projected(scene.load_baseline().site_boundary).representative_point()
    x, y = c.x + dx, c.y + dy
    shape = {
        "point": Point(x, y),
        "polyline": LineString([(x - size_m / 2, y), (x + size_m / 2, y)]),
        "area": box(x - size_m / 2, y - size_m / 2, x + size_m / 2, y + size_m / 2),
    }[kind]
    return mapping(gpd.GeoSeries([shape], crs=PROJECTED_CRS).to_crs(WGS84_CRS).iloc[0])


def _card(card_type: str, params: dict | None = None, id: str = "c", **at) -> Intervention:
    spec = next(c for c in CARDS if c.card_type == card_type)
    defaults = {p.key: p.default for p in spec.params}
    return Intervention(
        id=id, card_type=card_type, geometry=_geometry(spec.placement_type, **at), params={**defaults, **(params or {})},
        created_at=CREATED,
    )


def test_every_parameter_has_a_real_default() -> None:
    for card in CARDS:
        for param in card.params:
            assert param.default not in (None, "", "unknown"), (card.card_type, param.key)
            if param.type == "select":
                assert param.default in param.options
                assert "unknown" not in param.options


@pytest.mark.parametrize("card_type", [c.card_type for c in CARDS])
def test_every_card_evaluates_and_costs_something(card_type: str) -> None:
    output = scene._evaluate([_card(card_type)]).output
    assert output.indicators["cost"][0] > 0


def test_cards_of_the_earlier_catalogue_load_as_todays() -> None:
    def old(card_type: str, params: dict) -> dict:
        return {"id": "x", "card_type": card_type, "params": params, "geometry": {}, "created_at": CREATED}

    assert upgrade(old("change_ground_cover", {"cover_type": "lawn"}))["card_type"] == "plant_lawn"
    assert upgrade(old("change_ground_cover", {"cover_type": "meadow"}))["card_type"] == "plant_meadow"
    paving = upgrade(old("change_ground_cover", {"cover_type": "permeable_paving"}))
    assert (paving["card_type"], paving["params"]) == ("permeable_paving", {"material": "permeable_paving"})
    assert upgrade(old("change_ground_cover", {"cover_type": "wood"}))["card_type"] == "plant_wild_wood"
    assert upgrade(old("add_playground", {"age_range": "mixed"}))["params"] == {"style": "plastic"}
    assert upgrade(old("add_fitness_area", {"target_age": "teens"}))["params"] == {}
    assert upgrade(old("add_pergola", {"size": "large"}))["params"] == {"size": "large", "material": "wood"}
    assert upgrade(old("plant_grove", {"species": "unknown", "spacing": 5}))["params"]["species"] == DEFAULT_SPECIES
    today = old("plant_tree", {"species": "oak", "canopy_diameter": 1.0})
    assert upgrade(today) == today
    known = {c.card_type for c in CARDS}
    for card_type in ("change_ground_cover", "plant_grove", "add_playground", "add_fitness_area"):
        assert upgrade(old(card_type, {}))["card_type"] in known


def test_the_example_scenarios_are_of_todays_catalogue() -> None:
    from civic_engagement.store.scenarios import list_scenarios, read_scenario

    known = {c.card_type for c in CARDS}
    for info in list_scenarios():
        for card in read_scenario(info.id)[1]:
            assert card.card_type in known


def test_a_wild_wood_mixes_young_trees_and_shrubs_whose_crowns_stay_in_the_stand() -> None:
    wood = _card("plant_wild_wood", {"spacing": 3.0}, size_m=24.0)
    layout = build_layout(scene.load_baseline(), [wood])
    trees = [s for s in layout.trees if s.intervention_id == "c"]
    shrubs = [e for e in layout.entries if e.element is not None and e.element.type == "shrub"]
    covers = [e.cover.cover_type for e in layout.entries if e.cover is not None and e.cover.intervention_id == "c"]
    assert covers == ["wood"]
    assert len(trees) > 10 and len(shrubs) > 10
    assert {t.species for t in trees} <= set(WILD_WOOD_SPECIES) and len({t.species for t in trees}) > 1
    assert {t.max_diameter for t in trees} == {WILD_WOOD_CROWN_PER_SPACING * 3.0}
    # Same wood every time.
    again = build_layout(scene.load_baseline(), [wood])
    assert [t.species for t in again.trees if t.intervention_id == "c"] == [t.species for t in trees]


def test_a_wild_wood_absorbs_no_more_co2_than_its_area_of_crowns() -> None:
    wood = _card("plant_wild_wood", {"spacing": 3.0}, size_m=24.0)
    from bologna_civic_dt.parameters import CO2_SEQUESTRATION_KG_PER_M2_CANOPY_PER_YEAR

    co2 = lambda cards: scene._evaluate(cards).output.indicators["co2_annual"][-1]
    gained = co2([wood]) - co2([])
    # Crowns overlap at most a few times over, not ten.
    assert 0 < gained <= 3 * 24 * 24 * CO2_SEQUESTRATION_KG_PER_M2_CANOPY_PER_YEAR


def test_a_groves_crowns_stop_where_they_meet() -> None:
    from bologna_civic_dt.parameters import CO2_SEQUESTRATION_KG_PER_M2_CANOPY_PER_YEAR

    grove = _card("plant_grove", {"spacing": 5.0}, size_m=30.0)
    trees = [s for s in build_layout(scene.load_baseline(), [grove]).trees if s.intervention_id == "c"]
    assert len(trees) > 10
    assert {t.max_diameter for t in trees} == {GROVE_CROWN_PER_SPACING * 5.0}
    co2 = lambda cards: scene._evaluate(cards).output.indicators["co2_annual"][-1]
    # Grown up, about its own area in crowns: not three times it.
    assert 0 < co2([grove]) - co2([]) <= 1.5 * 30 * 30 * CO2_SEQUESTRATION_KG_PER_M2_CANOPY_PER_YEAR


def test_permeable_paving_raises_the_permeable_surface() -> None:
    from bologna_civic_dt.indicators import indicator_values

    # Over the paved part of the square (over a lawn it would change
    # nothing: both let the rain in).
    paving = next(c for c in scene.load_baseline().covers if c.cover_type == "paving")
    at = to_projected(paving.geometry).representative_point()
    pavers = Intervention(
        id="p", card_type="permeable_paving", params={"material": "grass_pavers"}, created_at=CREATED,
        geometry=mapping(gpd.GeoSeries([at.buffer(6)], crs=PROJECTED_CRS).to_crs(WGS84_CRS).iloc[0]),
    )
    as_is = indicator_values(scene._as_is().output, 0)["permeable_surface_pct"]
    paved = indicator_values(scene._evaluate([pavers]).output, 0)
    assert paved["permeable_surface_pct"] > as_is
    assert paved["space_use_pct"]["grass_pavers"] > 0


def _rasters(cards: list[Intervention], t: int = 0):
    from bologna_civic_dt.field_grid import rasterize
    from bologna_civic_dt.pack import assemble_all

    elements, covers = assemble_all(scene._evaluate(cards), t)
    return rasterize(scene.load_baseline().site_boundary, elements, covers)


def test_a_green_pergola_shades_with_its_leaves_and_cools_under_them() -> None:
    plain = _rasters([_card("add_pergola")])
    green = _rasters([_card("add_green_pergola")])
    assert plain.pergola.sum() > 0 and plain.climber.sum() == 0
    assert green.climber.sum() == pytest.approx(plain.pergola.sum())
    assert green.canopy_deciduous.sum() > plain.canopy_deciduous.sum()


def test_a_ground_level_fountain_cools_and_a_drinking_fountain_does_not() -> None:
    none = _rasters([])
    splash = _rasters([_card("add_splash_fountain", {"size": "large"})])
    drinking = _rasters([_card("add_drinking_fountain")])
    assert (splash.fountain_distance < none.fountain_distance).any()
    assert (splash.fountain_distance == 0).sum() >= math.pi * 4.5**2 * 0.8
    assert np.array_equal(drinking.fountain_distance, none.fountain_distance)


def test_a_natural_playground_costs_less_and_stores_less_heat_than_a_plastic_one() -> None:
    from bologna_civic_dt.parameters import GROUND_HEAT_C, SURFACES

    plastic = _card("add_playground", {"style": "plastic"})
    natural = _card("add_playground", {"style": "natural"})
    cost = lambda card: scene._evaluate([card]).output.indicators["cost"][0]
    assert cost(natural) < cost(plastic)
    heat = lambda card: float(
        (_rasters([card]).surface * np.array([GROUND_HEAT_C[s] for s in SURFACES])[:, None, None]).sum()
    )
    assert heat(natural) < heat(plastic)
