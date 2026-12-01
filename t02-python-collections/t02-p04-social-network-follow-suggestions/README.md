# Social Network Follow Suggestions

## Problem Overview

Social platforms often recommend new accounts by examining who a user's existing followees already follow. Accounts followed by multiple people in a user's immediate circle receive higher ranking, while the user themselves and anyone they already follow are excluded.

## Approach

- Represent the directed follow graph as `Mapping[str, set[str]]` for O(1) average-time membership lookups.
- Walk each direct followee's outgoing set and accumulate endorsement counts with `dict.get(candidate, 0)`.
- Filter out `target_handle` and any handle already in `existing_followees`.
- Sort the `(handle, count)` pairs with key `lambda entry: (-entry[1], entry[0])` so higher counts rank first and equal counts break ties alphabetically.

## Sample Usage

```python
from follow_suggestions import recommend_followees

network = {
    "neha": {"arjun", "divya", "kabir"},
    "arjun": {"divya", "tara", "siddharth"},
    "divya": {"tara", "kabir", "mehak"},
    "kabir": {"neha", "siddharth"},
}

suggestions = recommend_followees(network, "neha")
# [('siddharth', 2), ('tara', 2), ('mehak', 1)]
```

## Running the Demo

```powershell
python t02-p04-social-network-follow-suggestions/src/follow_suggestions/suggestions.py
```
