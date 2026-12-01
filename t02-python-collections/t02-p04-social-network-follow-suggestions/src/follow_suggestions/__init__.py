"""Social Network Follow Suggestions package.

Exposes graph-traversal helpers that recommend accounts to follow based on
second-degree followee overlap, ranked by mutual connection count and handle.

Author: Ashish Srivastava
Date: 01/12/2026
"""

from __future__ import annotations

from follow_suggestions.suggestions import (
    FollowGraph,
    RankedSuggestion,
    recommend_followees,
    tally_candidate_connections,
)

__all__ = [
    "FollowGraph",
    "RankedSuggestion",
    "recommend_followees",
    "tally_candidate_connections",
]
