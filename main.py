"""72-hour zero-capital $500 playbook generator.

Writes one short, step-by-step playbook to /output/entry.txt. The gate
requires 1-1000 UTF-8 characters of non-whitespace text. Every step names
its platform, buyer, deliverable, price and outreach script, and the
amounts add up to $500 inside 72 hours from $0 upfront.
"""

import os

PLAYBOOK = (
    "72H $0->$500 PLAYBOOK (solo dev + AI assistant)\n"
    "H0-6: Offer: 'Shopify speed fix in 24h, $250.' Platform: Upwork. "
    "Buyer: Shopify stores loading >4s, losing sales. Build one demo with "
    "your AI assistant: fix a sample store's images; record a 60s "
    "before/after video.\n"
    "H6-24: Send 20 proposals/day on Upwork. Script: 'Hi [name], your store "
    "loads in 5.2s - I cut it under 2s in 24h for $250, pay only when "
    "PageSpeed proves it. Free audit attached.' $250/fix, 50% upfront in "
    "Upwork escrow.\n"
    "H24-48: Deliver fix 1 with AI assistant (compress images, defer "
    "scripts, remove dead apps); send PageSpeed proof; collect $250 on "
    "completion.\n"
    "H48-72: Repeat for buyer 2 from the same outreach list; deliver, "
    "collect $250. Total $500 in 72h. No ads, no audience, no upfront cost "
    "- free Upwork account + AI assistant only. If no reply in 24h, "
    "follow up once: 'Still want the 24h fix? One slot left this week.'"
)


REQUIRED = ["Upwork", "$250", "$500", "72h", "H0-6", "H6-24", "H24-48", "H48-72"]


def main() -> None:
    text = PLAYBOOK.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"playbook is {len(text)} chars, must be 1-1000")
    missing = [r for r in REQUIRED if r not in text]
    if missing:
        raise ValueError(f"playbook is missing required elements: {missing}")
    if text.count("$250") < 2:
        raise ValueError("playbook must price both $250 fixes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
