from bologna_civic_dt.pack import UrbanPack
from bologna_civic_dt.phases import PHASES
from civic_engagement.domain import active_pack
from civic_engagement.phases import OPERATIONS, check


def test_phases():
    check(PHASES)  # as when the pack registers
    assert UrbanPack.phases is PHASES and active_pack().phases is PHASES
    assert [phase.id for phase in PHASES] == ["information", "listening", "codesign", "restitution"]
    assert all(phase.views and set(phase.operations) <= set(OPERATIONS) for phase in PHASES)
    may = {phase.id: phase.operations for phase in PHASES}
    assert may == {
        "information": [],
        "listening": ["notes.edit"],
        "codesign": ["interventions.edit", "scenarios.edit"],
        "restitution": [],
    }
    # Each phase's default view, the first.
    assert [phase.views[0] for phase in PHASES] == ["as-is", "listening", "needs", "results"]
