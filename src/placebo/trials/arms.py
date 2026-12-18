"""The five ways every task runs. Each arm gets its own fresh workspace with only
its Skills on disk, so a Skill that isn't in the arm can't be read by accident."""

ARMS = {
    "bare": [],                          # no Skills
    "placebo": ["skills/placebo"],       # length-matched fakes with the same descriptions
    "anthropic": ["skills/anthropic"],   # Anthropic's sales plugin Skills
    "zaki": ["skills/zaki"],             # Skills written from real GTM work
    "zaki-forced": ["skills/zaki"],      # same Skills, dispatched by name so they always load
}
NEIGHBOURS = "skills/neighbours"         # installed in every arm, so Skills compete like they do for real users
