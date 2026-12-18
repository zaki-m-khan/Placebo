"""Command line entry point.

    placebo week     --market synthetic --arm zaki        # run one GTM week in the practice market
    placebo digest   --market personal  --config config/club.yaml   # weekly signals digest on a real pipeline
    placebo review                                         # approve, edit or drop drafts in the outbox
    placebo trial    --task tasks/outbound --arms bare,placebo,anthropic,zaki,zaki-forced --k 5
    placebo report   results/<run_id>
"""

import typer

app = typer.Typer(help="Placebo: GTM agent and Skill trials.")


@app.command()
def week(market: str = "synthetic", arm: str = "zaki", seed: int = 0) -> None:
    """Run one full GTM week: score, research, draft, clean the CRM, diagnose the funnel."""
    raise NotImplementedError


@app.command()
def digest(market: str = "personal", config: str = "config/club.yaml") -> None:
    """Check signals for every watched company and write this week's digest and drafts."""
    raise NotImplementedError


@app.command()
def review() -> None:
    """Walk through pending drafts. Each one is sent, edited or dropped by a person."""
    raise NotImplementedError


@app.command()
def trial(task: str, arms: str = "bare,placebo,anthropic,zaki,zaki-forced", k: int = 5) -> None:
    """Run a task k times under each arm and write results."""
    raise NotImplementedError


@app.command()
def report(run_dir: str) -> None:
    """Print pass rates, pass^k, signal scores and a verdict for each Skill."""
    raise NotImplementedError
