"""The views of Bologna's participatory process (the core's
civic_engagement/views.py): what a screen shows, among the core's panels.
The phases (phases.py) name them; the container site picks one with
`#view=<id>` in the app's URL. A first proposal, to be checked with the
facilitators."""

from civic_engagement.models.schema import ViewSpec

# The pieces the views are made of.
_TABS = ["tab.2d", "tab.3d", "tab.indicators"]
# The site as it is: the tabs, the indicators, the felt temperature, the year.
_SITE = [*_TABS, "kpi", "thermal", "time", "legend"]
# Placing cards and saving scenarios (both also need the phase).
_DESIGN = ["notes", "cards", "interventions", "scenarios"]

VIEWS: list[ViewSpec] = [
    # Information: the site as it is, no interventions; its images (editors).
    ViewSpec(
        id="as-is", label="Situazione attuale", label_en="Current situation", panels=[*_SITE, "export"],
        intervention_mode="hidden",
    ),
    # Listening: the same, with the needs.
    ViewSpec(id="listening", label="Ascolto", label_en="Listening", panels=[*_SITE, "notes"], intervention_mode="hidden"),
    # Co-design, first: the needs heard (no new ones: the phase).
    ViewSpec(id="needs", label="Bisogni", label_en="Needs", panels=[*_SITE, "notes"], intervention_mode="hidden"),
    # Co-design: cards placed on the map, as cards; no indicators over time.
    ViewSpec(
        id="proposals",
        label="Proposte",
        label_en="Proposals",
        panels=["tab.2d", "tab.3d", "kpi", "legend", *_DESIGN],
        intervention_mode="cards",
    ),
    # Co-design: what the cards do, over the years.
    ViewSpec(
        id="simulation",
        label="Simulazione",
        label_en="Simulation",
        panels=[*_SITE, *_DESIGN, "interventionMode", "export"],
    ),
    # Co-design: two scenarios side by side.
    ViewSpec(
        id="comparison",
        label="Confronto",
        label_en="Comparison",
        panels=[*_TABS, "kpi", "time", "legend", "compare", "export"],
    ),
    # Restitution: the team's saved scenarios, one at a time, read-only
    # (never its current scene); their images (editors).
    ViewSpec(
        id="restitution", label="Restituzione", label_en="Restitution",
        panels=[*_SITE, "interventions", "savedScenarios", "export"],
    ),
]
