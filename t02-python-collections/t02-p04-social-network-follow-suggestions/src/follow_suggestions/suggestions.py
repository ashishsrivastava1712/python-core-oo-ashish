"""Social Network Follow Suggestions (Topic 2.4 - Intermediate).

Problem:
    Given a directed social graph ``follows: dict[str, set[str]]`` mapping
    each user to the set of accounts they follow, recommend new accounts for
    a target ``user``. Exclude accounts the user already follows and the user
    themselves, and rank candidates by mutual-followee count descending
    (breaking ties alphabetically by account name).

Approach:
    1. Look up the set of accounts that ``user`` already follows.
    2. For each followed friend, inspect the accounts that friend follows.
    3. Skip ``user`` and anyone already followed; increment the candidate's
       mutual count in a dictionary.
    4. Sort ``(candidate, count)`` pairs by ``(-count, candidate)``.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations


def suggest_follows(
    follows: dict[str, set[str]],
    user: str,
) -> list[tuple[str, int]]:
    """Recommend accounts to follow ranked by mutual connections.

    Args:
        follows: Mapping from each account name to the set of accounts it follows.
        user: Account name for whom suggestions are generated.

    Returns:
        List of ``(account, mutual_count)`` tuples sorted by ``mutual_count``
        descending and ``account`` ascending on ties.
    """
    # Accounts the target user already follows (empty set if user is new).
    already_following = follows.get(user, set())
    mutual_counts: dict[str, int] = {}

    # Check who each followed account follows (friends-of-friends).
    for friend in already_following:
        # Set difference quickly filters out the user and existing followees.
        candidates = follows.get(friend, set()) - already_following - {user}
        for candidate in candidates:
            mutual_counts[candidate] = mutual_counts.get(candidate, 0) + 1

    # Sort by highest mutual count first, then alphabetically on ties.
    return sorted(mutual_counts.items(), key=lambda item: (-item[1], item[0]))


if __name__ == "__main__":
    sample_follows: dict[str, set[str]] = {
        "asha": {"ravi", "meena"},
        "ravi": {"john", "priya", "meena"},
        "meena": {"john", "asha"},
    }
    print(suggest_follows(sample_follows, "asha"))
