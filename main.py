from __future__ import annotations

from player import Player
from events import build_events, maybe_growth_spurt, random_year_events


def prompt_choice(num_choices: int) -> int:
    while True:
        raw = input("Choose an option: ").strip()
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= num_choices:
                return idx - 1
        print("Please enter a valid option number.")


def strengths_and_weaknesses(player: Player) -> tuple[list[str], list[str]]:
    items = {
        "Shooting touch": player.skill_bias["shooting"],
        "Defensive instincts": player.skill_bias["defense"],
        "Playmaking feel": player.skill_bias["playmaking"],
        "Finishing craft": player.skill_bias["finishing"],
        "Work habits": player.work_ethic,
        "Self-belief": player.confidence,
    }

    ranked = sorted(items.items(), key=lambda x: x[1], reverse=True)
    strengths = [name for name, _ in ranked[:3]]
    weaknesses = [name for name, _ in ranked[-2:]]
    return strengths, weaknesses


def print_final_summary(player: Player) -> None:
    low, high = player.projected_height_range()
    style = player.playstyle_archetype()
    strengths, weaknesses = strengths_and_weaknesses(player)

    print("\n" + "=" * 48)
    print(f"Early Development Summary for {player.name} (Age 12)")
    print("=" * 48)
    print(f"Height projection: {low}\" to {high}\"")
    print(f"Playstyle archetype: {style}")
    print("Strength tendencies: " + ", ".join(strengths))
    print("Weakness tendencies: " + ", ".join(weaknesses))
    print("Personality summary: " + player.personality_summary())
    print("\n(Exact hidden ratings remain unrevealed.)")


def run() -> None:
    print("=== Basketball Life Sim: Early Years (Ages 4-12) ===")
    name = input("Enter player name: ").strip() or "Player"
    player = Player(name=name)
    all_events = build_events()

    while player.age <= 12:
        print(f"\nAge {player.age}:")

        yearly_events = random_year_events(all_events)
        for event in yearly_events:
            print(f"\n{event.title}")
            print(event.description)
            for i, choice in enumerate(event.choices, start=1):
                print(f"  {i}. {choice.text}")

            selected = prompt_choice(len(event.choices))
            event.choices[selected].effect(player)
            player.clamp_hidden()

        if maybe_growth_spurt(player, player.age):
            print("\nA growth spurt hits this year. You feel taller and a little different physically.")

        player.apply_annual_growth()

        if player.age == 12:
            break
        player.age += 1

    print_final_summary(player)


if __name__ == "__main__":
    run()
