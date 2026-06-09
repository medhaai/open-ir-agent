from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class ProviderRecommendation:
    provider: str
    reason: str
    best_for: str


RECOMMENDATIONS = (
    ProviderRecommendation(
        provider="OpenAI",
        reason="Best all-around starting point for many teams.",
        best_for="general-purpose assistants, broad ecosystem support, and a simple default",
    ),
    ProviderRecommendation(
        provider="Claude",
        reason="Strong choice for careful writing and long-form analysis.",
        best_for="memos, narrative drafting, policy writing, and reflective analysis",
    ),
    ProviderRecommendation(
        provider="Gemini",
        reason="Best if your workflow is already centered on Google tools.",
        best_for="Google Workspace users, Drive-heavy teams, and a Google-first rollout",
    ),
)


def pick_provider(goal: str) -> ProviderRecommendation:
    text = goal.lower()
    if any(token in text for token in ("google", "workspace", "gmail", "docs", "drive")):
        return RECOMMENDATIONS[2]
    if any(token in text for token in ("writing", "memo", "analysis", "policy", "draft")):
        return RECOMMENDATIONS[1]
    return RECOMMENDATIONS[0]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="OPEN IR Agent helper CLI")
    parser.add_argument("--goal", default="general-purpose default", help="Describe the use case you want help with")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    recommendation = pick_provider(args.goal)
    print(f"Recommended provider: {recommendation.provider}")
    print(f"Why: {recommendation.reason}")
    print(f"Best for: {recommendation.best_for}")


if __name__ == "__main__":
    main()
