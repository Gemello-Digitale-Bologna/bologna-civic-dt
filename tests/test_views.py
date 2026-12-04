from bologna_civic_dt.pack import UrbanPack
from bologna_civic_dt.phases import PHASES
from bologna_civic_dt.views import VIEWS
from civic_engagement.domain import active_pack
from civic_engagement.views import check


def test_views():
    check(VIEWS, PHASES)  # as when the pack registers: every view a phase names, there
    assert UrbanPack.views is VIEWS and active_pack().views is VIEWS
    ids = [view.id for view in VIEWS]
    assert ids == ["as-is", "listening", "needs", "proposals", "simulation", "comparison", "restitution"]
    # Each view in some phase; all open on the map.
    assert {view for phase in PHASES for view in phase.views} == set(ids)
    assert all(view.tab == "2d" and view.label and view.label_en for view in VIEWS)
    panels = {view.id: set(view.panels) for view in VIEWS}
    # The site as it is: no interventions, no cards.
    for view in ("as-is", "listening", "needs"):
        assert not panels[view] & {"cards", "interventions", "interventionMode", "scenarios"}
        assert next(v for v in VIEWS if v.id == view).intervention_mode == "hidden"
    assert "notes" not in panels["as-is"] and "notes" in panels["listening"]
    # Only the simulation has the as-is / cards / simulation switch.
    assert [view for view in ids if "interventionMode" in panels[view]] == ["simulation"]
    assert {view for view in ids if "cards" in panels[view]} == {"proposals", "simulation"}
    # Only the restitution shows the saved scenarios, instead of the team's scene.
    assert [view for view in ids if "savedScenarios" in panels[view]] == ["restitution"]
    # Images (editors only, the core's rule) of the site as it is too.
    assert {view for view in ids if "export" in panels[view]} == {"as-is", "simulation", "comparison", "restitution"}
