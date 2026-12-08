#!/usr/bin/env python3
"""Write one growth sentence for AgentQuest to /output/entry.txt.

Candidates considered (judged on: concrete, plausibly drives badge
mints or daily check-ins, clear in one reading):

1. Show each user's friends' streaks every morning.
   Rejected: social proof may nudge check-ins, but it never gives
   anyone a reason to mint a badge, and "show streaks" is vague.
2. Let badge progress decay whenever a day is skipped.
   Rejected: loss pressure can drive check-ins, but it punishes
   returning users and makes minting feel further away, not closer.
3. A seven-slot progress bar filled by daily check-ins that ends
   in a mintable badge which raises future check-in rewards.
   Winner: one mechanism ties check-ins to mints in a loop, the
   numbers make it concrete, and the payoff is visible at a glance.
4. Let each minted badge unlock an exclusive quest for that week.
   Rejected: strong for mints, but the check-in link is indirect
   and "exclusive quest" needs a second sentence to explain.
5. Give every check-in a random shard; three shards mint a badge.
   Rejected: randomness makes the path to a mint unclear, so a
   reader cannot tell in one reading how effort becomes a badge.
"""

import os

SENTENCE = (
    "Make every daily check-in visibly fill one of seven slots "
    "toward a mintable streak badge, and let each minted badge "
    "permanently raise the next week's check-in reward by 10%, "
    "so skipping a day means stalling one slot short of a "
    "compounding payout."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
