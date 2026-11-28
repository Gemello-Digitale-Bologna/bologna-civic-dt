"""Cards turned off (the core's `Intervention.enabled`): the scene, the
felt-temperature field and the deferred indicators are computed as if they
weren't there."""

from civic_engagement import scene
from civic_engagement.domain import active_pack
from civic_engagement.models.schema import Intervention
from civic_engagement.store import state
from civic_engagement.store.state import SessionStore
from civic_engagement.store.storage import LocalStorage
from bologna_civic_dt import felt_field


def _replant() -> tuple[Intervention, int]:
    """A tree planted where a baseline tree is to be cut, and the year after
    both: the stump's, or the new tree's."""
    tree = next(e for e in scene.load_baseline().elements if e.type == "tree" and e.properties.get("cut_year") is not None)
    replant = Intervention(
        id="replant", card_type="plant_tree", geometry=tree.geometry,
        params={"species": tree.properties.get("species", "unknown"), "canopy_diameter": 3.0},
        created_at="2026-11-27T00:00:00+00:00", replaces_element_id=tree.id, planted_year=0,
    )
    return replant, min(tree.properties["cut_year"] + 1, scene.MAX_T)


def test_a_replant_turned_off_brings_the_stump_back() -> None:
    replant, t = _replant()
    off = replant.model_copy(update={"enabled": False})
    pack = active_pack()
    as_is = pack.assemble(scene._as_is(), t)[0]
    replanted = pack.assemble(scene.evaluation([replant]), t)[0]
    assert any(e.intervention_id == "replant" for e in replanted)
    assert replanted != as_is
    # Off: the as-is evaluation itself, the baseline tree (a stump) included.
    assert scene.evaluation([off]) is scene._as_is()
    assert scene.interventions_key([off]) == scene.interventions_key([])
    assert pack.assemble(scene.evaluation([off]), t)[0] == as_is


def test_fields_and_deferred_indicators_ignore_cards_off(tmp_path, monkeypatch) -> None:
    replant, _ = _replant()
    off = replant.model_copy(update={"enabled": False})
    monkeypatch.setattr(state, "store", SessionStore(LocalStorage(tmp_path), "session.json"))
    monkeypatch.setattr(scene, "store", state.store)
    state.store.replace([off])
    current = felt_field.thermal_field(0, 7, 15)
    as_is = felt_field.thermal_field(0, 7, 15, as_is=True)
    assert current.data == as_is.data and current.mean_felt_c == as_is.mean_felt_c
    assert active_pack().deferred_values([off], 0) == active_pack().deferred_values([], 0)


def test_a_saved_scenarios_field_to_compare(tmp_path, monkeypatch) -> None:
    """`scenario=`: the field of a saved scenario's cards, the session's
    left alone."""
    from civic_engagement.store import storage
    from civic_engagement.store.scenarios import library, save_scenario

    replant, _ = _replant()
    monkeypatch.setenv("CIVIC_ENGAGEMENT_STATE", str(tmp_path))
    storage.state_storage.cache_clear()
    monkeypatch.setattr(state, "store", SessionStore(LocalStorage(tmp_path), "session.json"))
    monkeypatch.setattr(scene, "store", state.store)
    try:
        save_scenario("Idea", [replant], False, *library())
        state.store.replace([replant])
        current = felt_field.thermal_field(0, 7, 15)
        state.store.replace([])
        saved = felt_field.thermal_field(0, 7, 15, scenario="idea")
    finally:
        storage.state_storage.cache_clear()
    assert (saved.scenario, current.scenario) == ("idea", "current")
    # The replant's field, not the as-is one.
    assert saved.data == current.data
    assert saved.data != felt_field.thermal_field(0, 7, 15, as_is=True).data
