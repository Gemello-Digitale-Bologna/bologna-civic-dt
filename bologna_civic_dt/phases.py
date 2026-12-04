"""The phases of Bologna's participatory process (the core's
civic_engagement/phases.py): what editors may change in each, and the views
a screen may show (the first, the phase's default). The manager moves each
team from one to another (the core's README, "Teams")."""

from civic_engagement.models.schema import PhaseSpec
from civic_engagement.phases import INTERVENTIONS_EDIT, NOTES_EDIT, SCENARIOS_EDIT

PHASES: list[PhaseSpec] = [
    # The site as it is: nothing to change.
    PhaseSpec(id="information", label="Informazione", label_en="Information", views=["as-is"]),
    # The participants' needs ("bisogni"), as notes on the map.
    PhaseSpec(id="listening", label="Ascolto", label_en="Listening", operations=[NOTES_EDIT], views=["listening"]),
    # Proposals: cards placed, scenarios saved and compared; no new needs.
    PhaseSpec(
        id="codesign",
        label="Co-design",
        label_en="Co-design",
        operations=[INTERVENTIONS_EDIT, SCENARIOS_EDIT],
        views=["needs", "proposals", "simulation", "comparison"],
    ),
    # Each team's results, shown to the plenary: nothing to change.
    PhaseSpec(id="restitution", label="Restituzione", label_en="Restitution", views=["restitution"]),
    # The process is over: the screens show a closing page, nothing else.
    PhaseSpec(id="closed", label="Chiuso", label_en="Closed", closed=True),
]
