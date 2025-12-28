from __future__ import annotations

import logging
import math

import click
import coloredlogs

__version__ = "0.0.1"

coloredlogs.install()
logger: logging.Logger = logging.getLogger(__name__)

OUTPUT_TEMPLATE = """\
altitude: {altitude}
total_ascent: {total_ascent}
total_descent: {total_descent}"""


def calculate_ascent(horizontal_distance: float, angle: float) -> float:
    """Calculates the vertical ascent.

    Solves using trigonometry to find the vertical ascent given a horizontal distance and angle.

    Args:
        horizontal_distance: horizontal distance traveled.
        angle: angle of ascent.

    Returns:
        float: vertical ascent
    """
    return horizontal_distance * math.tan(math.radians(angle))


@click.group(invoke_without_command=True)
@click.option(
    "--verbose",
    "-v",
    count=True,
    help="Increase verbosity (can be used additively)",
)
@click.option(
    "--quiet",
    "-q",
    count=True,
    help="Decrease verbosity (can be used additively)",
)
@click.argument(
    "distance_angle",
    nargs=-1,
    required=True,
)
@click.version_option(version=__version__, prog_name="")
@click.pass_context
def cli(ctx: click.Context, verbose: int, quiet: int, distance_angle: list[str]) -> None:
    """
    \bAscent Calculator
    """  # noqa: D415, D212, D205, D301
    # The verbosity flag handling is partially taken from `hatch`:
    # https://github.com/pypa/hatch/tree/master
    # Configure logging
    verbosity = 2 + verbose - quiet
    verbosity_levels = {
        0: logging.ERROR,
        1: logging.WARNING,
        2: logging.INFO,
        3: logging.DEBUG,
        4: logging.NOTSET,
    }
    coloredlogs.set_level(verbosity_levels.get(verbosity, logging.NOTSET))

    distance_angle_numeric: list[tuple[float, float]] = [tuple(map(float, pair.split(","))) for pair in distance_angle]

    ascents = [calculate_ascent(*pair) for pair in distance_angle_numeric]
    altitude = sum(ascents)
    total_ascent = sum([ascent for ascent in ascents if ascent > 0])
    total_descent = sum([ascent for ascent in ascents if ascent < 0])

    print(OUTPUT_TEMPLATE.format(altitude=altitude, total_ascent=total_ascent, total_descent=total_descent))


def main() -> int:
    try:
        cli()
    except Exception:
        logger.exception("An unexpected error occurred.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
