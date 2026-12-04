from bologna_civic_dt.pack import UrbanPack
from bologna_civic_dt.phases import PHASES
from civic_engagement.domain import active_pack
from civic_engagement.phases import OPERATIONS, check


def test_phases():
    check(PHASES)  # as when the pack registers
    assert UrbanPack.phases is PHASES and active_pack().phases is PHASES
    assert [phase.id for phase in PHASES] == ["information", "listening", "codesign", "restitution", "closed"]
    # Every phase but the last shows something; the last, only a closing page.
    open_phases, closed = PHASES[:-1], PHASES[-1]
    assert all(phase.views and set(phase.operations) <= set(OPERATIONS) for phase in open_phases)
    assert closed.closed and not closed.views and not any(phase.closed for phase in open_phases)
    may = {phase.id: phase.operations for phase in PHASES}
    assert may == {
        "information": [],
        "listening": ["notes.edit"],
        "codesign": ["interventions.edit", "scenarios.edit"],
        "restitution": [],
        "closed": [],
    }
    # Each phase's default view, the first; the restitution has only its own.
    assert [phase.views[0] for phase in open_phases] == ["as-is", "listening", "needs", "restitution"]
    assert PHASES[3].views == ["restitution"]
