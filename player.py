from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict
import random


SKILL_AREAS = ("shooting", "defense", "playmaking", "finishing")


@dataclass
class Player:
    name: str
    age: int = 4
    enjoyment: int = 65

    # Hidden attributes
    height_base: float = field(default_factory=lambda: random.uniform(62.0, 72.0))
    height_potential_modifier: float = field(default_factory=lambda: random.uniform(-2.0, 2.0))
    athleticism_modifier: float = field(default_factory=lambda: random.uniform(-1.0, 1.0))
    coordination_modifier: float = field(default_factory=lambda: random.uniform(-1.0, 1.0))
    skill_bias: Dict[str, float] = field(
        default_factory=lambda: {"shooting": 0.0, "defense": 0.0, "playmaking": 0.0, "finishing": 0.0}
    )
    work_ethic: float = field(default_factory=lambda: random.uniform(-0.3, 0.3))
    injury_risk: float = field(default_factory=lambda: random.uniform(-0.2, 0.2))
    confidence: float = field(default_factory=lambda: random.uniform(-0.3, 0.3))
    burnout_risk: float = field(default_factory=lambda: random.uniform(-0.2, 0.2))

    # Internal tracking for final summary
    growth_spurts: int = 0

    def clamp_hidden(self) -> None:
        self.height_potential_modifier = max(-8.0, min(8.0, self.height_potential_modifier))
        self.athleticism_modifier = max(-3.0, min(3.0, self.athleticism_modifier))
        self.coordination_modifier = max(-3.0, min(3.0, self.coordination_modifier))
        self.work_ethic = max(-2.5, min(2.5, self.work_ethic))
        self.injury_risk = max(-2.5, min(2.5, self.injury_risk))
        self.confidence = max(-2.5, min(2.5, self.confidence))
        self.burnout_risk = max(-2.5, min(2.5, self.burnout_risk))
        for skill in SKILL_AREAS:
            self.skill_bias[skill] = max(-3.0, min(3.0, self.skill_bias[skill]))

    def adjust_enjoyment(self, delta: int) -> None:
        self.enjoyment = max(0, min(100, self.enjoyment + delta))

    def apply_annual_growth(self) -> None:
        """Small yearly passive changes to height projection and related hidden traits."""
        # Better athleticism/coordination can contribute a little to long-term height realization.
        self.height_potential_modifier += (self.athleticism_modifier + self.coordination_modifier) * 0.05

        # Burnout and injuries can slightly lower confidence over time.
        self.confidence += -0.04 * max(0.0, self.burnout_risk) - 0.03 * max(0.0, self.injury_risk)

        # Enjoyment naturally affects confidence trend.
        if self.enjoyment >= 70:
            self.confidence += 0.07
        elif self.enjoyment <= 35:
            self.confidence -= 0.07

        self.clamp_hidden()

    def trigger_growth_spurt(self) -> None:
        self.growth_spurts += 1
        self.height_potential_modifier += random.uniform(0.7, 1.8)
        self.coordination_modifier += random.uniform(-0.2, 0.2)
        self.adjust_enjoyment(2)
        self.clamp_hidden()

    def projected_height_range(self) -> tuple[int, int]:
        center = self.height_base + self.height_potential_modifier
        spread = 2.5 + max(0.0, self.injury_risk) * 0.4
        return round(center - spread), round(center + spread)

    def playstyle_archetype(self) -> str:
        guard_score = self.skill_bias["playmaking"] + self.skill_bias["shooting"] + self.coordination_modifier
        forward_score = self.skill_bias["finishing"] + self.skill_bias["defense"] + self.athleticism_modifier
        if abs(guard_score - forward_score) < 0.8:
            return "Balanced"
        return "Guard-like" if guard_score > forward_score else "Forward-like"

    def personality_summary(self) -> str:
        tags = []
        if self.work_ethic > 0.9:
            tags.append("driven")
        elif self.work_ethic < -0.9:
            tags.append("laid-back")

        if self.confidence > 0.9:
            tags.append("self-assured")
        elif self.confidence < -0.9:
            tags.append("self-doubting")

        if self.burnout_risk > 0.9:
            tags.append("prone to burnout")
        elif self.burnout_risk < -0.9:
            tags.append("emotionally steady")

        if self.injury_risk > 0.9:
            tags.append("physically fragile")
        elif self.injury_risk < -0.9:
            tags.append("durable")

        if not tags:
            return "Still developing; temperament appears balanced for now."
        return "Shows signs of being " + ", ".join(tags[:-1]) + (" and " + tags[-1] if len(tags) > 1 else tags[0]) + "."
