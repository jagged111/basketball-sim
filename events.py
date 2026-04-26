from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, List
import random

from player import Player


@dataclass(frozen=True)
class Choice:
    text: str
    effect: Callable[[Player], None]


@dataclass(frozen=True)
class Event:
    title: str
    description: str
    choices: List[Choice]


def _skill(player: Player, key: str, amount: float) -> None:
    player.skill_bias[key] += amount


def build_events() -> List[Event]:
    return [
        Event(
            title="YMCA Sign-Up",
            description="A local YMCA youth program opens sign-ups this season.",
            choices=[
                Choice(
                    "Join and practice seriously.",
                    lambda p: (
                        setattr(p, "work_ethic", p.work_ethic + 0.35),
                        _skill(p, "defense", 0.25),
                        setattr(p, "burnout_risk", p.burnout_risk + 0.2),
                        p.adjust_enjoyment(-3),
                    ),
                ),
                Choice(
                    "Join, but focus on making friends.",
                    lambda p: (
                        setattr(p, "confidence", p.confidence + 0.2),
                        _skill(p, "playmaking", 0.2),
                        setattr(p, "work_ethic", p.work_ethic - 0.1),
                        p.adjust_enjoyment(5),
                    ),
                ),
                Choice(
                    "Skip organized ball and play at the park.",
                    lambda p: (
                        _skill(p, "finishing", 0.15),
                        setattr(p, "coordination_modifier", p.coordination_modifier + 0.1),
                        setattr(p, "work_ethic", p.work_ethic - 0.15),
                        p.adjust_enjoyment(2),
                    ),
                ),
            ],
        ),
        Event(
            title="After-School Focus",
            description="You have extra time after school this month.",
            choices=[
                Choice(
                    "Practice shooting form daily.",
                    lambda p: (
                        _skill(p, "shooting", 0.35),
                        setattr(p, "work_ethic", p.work_ethic + 0.2),
                        setattr(p, "burnout_risk", p.burnout_risk + 0.2),
                        p.adjust_enjoyment(-2),
                    ),
                ),
                Choice(
                    "Play pickup with older kids.",
                    lambda p: (
                        _skill(p, "playmaking", 0.25),
                        setattr(p, "confidence", p.confidence + 0.15),
                        setattr(p, "injury_risk", p.injury_risk + 0.15),
                        p.adjust_enjoyment(3),
                    ),
                ),
                Choice(
                    "Do a little of everything, casually.",
                    lambda p: (
                        _skill(p, "shooting", 0.1),
                        _skill(p, "defense", 0.1),
                        setattr(p, "burnout_risk", p.burnout_risk - 0.1),
                        p.adjust_enjoyment(4),
                    ),
                ),
            ],
        ),
        Event(
            title="Coach Feedback",
            description="A youth coach offers one key improvement area.",
            choices=[
                Choice(
                    "Accept defensive drills.",
                    lambda p: (
                        _skill(p, "defense", 0.35),
                        setattr(p, "work_ethic", p.work_ethic + 0.15),
                        setattr(p, "confidence", p.confidence - 0.05),
                        p.adjust_enjoyment(-1),
                    ),
                ),
                Choice(
                    "Ask for ball-handling work.",
                    lambda p: (
                        _skill(p, "playmaking", 0.35),
                        setattr(p, "coordination_modifier", p.coordination_modifier + 0.15),
                        setattr(p, "burnout_risk", p.burnout_risk + 0.1),
                        p.adjust_enjoyment(1),
                    ),
                ),
                Choice(
                    "Ignore advice and trust your instincts.",
                    lambda p: (
                        setattr(p, "confidence", p.confidence + 0.2),
                        setattr(p, "work_ethic", p.work_ethic - 0.15),
                        _skill(p, "finishing", 0.1),
                        p.adjust_enjoyment(2),
                    ),
                ),
            ],
        ),
        Event(
            title="Try Another Sport",
            description="Friends invite you to split time with another sport.",
            choices=[
                Choice(
                    "Run track in the off-season.",
                    lambda p: (
                        setattr(p, "athleticism_modifier", p.athleticism_modifier + 0.25),
                        setattr(p, "injury_risk", p.injury_risk - 0.1),
                        _skill(p, "shooting", -0.05),
                        p.adjust_enjoyment(1),
                    ),
                ),
                Choice(
                    "Play soccer for coordination.",
                    lambda p: (
                        setattr(p, "coordination_modifier", p.coordination_modifier + 0.25),
                        _skill(p, "defense", 0.15),
                        _skill(p, "finishing", -0.05),
                        p.adjust_enjoyment(2),
                    ),
                ),
                Choice(
                    "Stick only to basketball.",
                    lambda p: (
                        setattr(p, "work_ethic", p.work_ethic + 0.15),
                        setattr(p, "burnout_risk", p.burnout_risk + 0.2),
                        _skill(p, "shooting", 0.15),
                        p.adjust_enjoyment(-1),
                    ),
                ),
            ],
        ),
        Event(
            title="Motivation Swing",
            description="Some weeks basketball feels exciting, other weeks it feels repetitive.",
            choices=[
                Choice(
                    "Push through with strict routines.",
                    lambda p: (
                        setattr(p, "work_ethic", p.work_ethic + 0.3),
                        setattr(p, "burnout_risk", p.burnout_risk + 0.25),
                        setattr(p, "confidence", p.confidence + 0.1),
                        p.adjust_enjoyment(-4),
                    ),
                ),
                Choice(
                    "Take short breaks when needed.",
                    lambda p: (
                        setattr(p, "burnout_risk", p.burnout_risk - 0.2),
                        setattr(p, "work_ethic", p.work_ethic - 0.1),
                        setattr(p, "confidence", p.confidence + 0.05),
                        p.adjust_enjoyment(4),
                    ),
                ),
                Choice(
                    "Switch to trick shots and fun challenges.",
                    lambda p: (
                        _skill(p, "shooting", 0.15),
                        setattr(p, "confidence", p.confidence + 0.2),
                        _skill(p, "defense", -0.1),
                        p.adjust_enjoyment(5),
                    ),
                ),
            ],
        ),
    ]


def random_year_events(all_events: List[Event]) -> List[Event]:
    count = random.randint(1, 3)
    return random.sample(all_events, k=count)


def maybe_growth_spurt(player: Player, age: int) -> bool:
    base_chance = 0.10 if age <= 7 else 0.22
    chance = base_chance + max(0.0, player.athleticism_modifier) * 0.02
    if random.random() < min(0.35, chance):
        player.trigger_growth_spurt()
        return True
    return False
