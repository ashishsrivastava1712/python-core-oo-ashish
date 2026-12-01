"""Social Network Follow Suggestions.

Computes follow recommendations from a directed follow graph modeled as a
mapping from user handles to sets of followed handles. Counts how many of a
target user's direct followees follow each second-degree candidate, excludes
the user and existing followees, and sorts recommendations by descending
endorsement count with alphabetical handle tie-breaking.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from collections.abc import Mapping

FollowGraph = Mapping[str, set[str]]
RankedSuggestion = tuple[str, int]


def tally_candidate_connections(
    graph: FollowGraph,
    target_handle: str,
) -> dict[str, int]:
    """Count mutual-followee endorsements for every eligible candidate handle.

    Args:
        graph: Directed follow graph mapping each handle to the handles they follow.
        target_handle: Account handle requesting follow recommendations.

    Returns:
        Dictionary mapping each recommended handle to the number of direct
        followees who follow that handle.
    """
    # Retrieve the accounts already followed by the target user.
    existing_followees = graph.get(target_handle, set())
    candidate_counts: dict[str, int] = {}

    # Inspect second-degree neighbors reachable through each direct followee.
    for followee in existing_followees:
        second_degree = graph.get(followee, set())
        for candidate in second_degree:
            # Skip self-recommendations and accounts already followed.
            if candidate == target_handle or candidate in existing_followees:
                continue
            candidate_counts[candidate] = candidate_counts.get(candidate, 0) + 1

    return candidate_counts


def recommend_followees(
    graph: FollowGraph,
    target_handle: str,
) -> list[RankedSuggestion]:
    """Generate ranked follow suggestions for a social network user.

    Suggestions are ordered by descending endorsement count, breaking ties
    lexicographically by account handle in ascending order.

    Args:
        graph: Directed follow graph mapping each handle to followed handles.
        target_handle: Account handle to compute suggestions for.

    Returns:
        Ranked list of (handle, mutual_followee_count) tuples.
    """
    scores = tally_candidate_connections(graph, target_handle)

    # Sort descending by score (-count) and ascending by handle for deterministic ties.
    return sorted(scores.items(), key=lambda entry: (-entry[1], entry[0]))


def _run_demo() -> None:
    """Run a sample recommendation query on a small social follow graph."""
    network: dict[str, set[str]] = {
        "neha": {"arjun", "divya", "kabir"},
        "arjun": {"divya", "tara", "siddharth"},
        "divya": {"tara", "kabir", "mehak"},
        "kabir": {"neha", "siddharth"},
    }
    requester = "neha"

    suggestions = recommend_followees(network, requester)
    print(f"Follow suggestions for '{requester}': {suggestions}")


if __name__ == "__main__":
    _run_demo()
