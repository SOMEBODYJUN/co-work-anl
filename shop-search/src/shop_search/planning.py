"""The workflow handoff is guidance for an AI, not a generated query plan."""


NEXT_ACTION = (
    "The AI should first read the complete workflow via `shop-search workflow` or MCP `get_research_workflow`, then interpret the need, research the category, choose searches, "
    "read original sources, discover and compare candidates, investigate counter-evidence, "
    "and record evidence, unresolved questions and its own assessment. "
    "Use the host's search/browser tools or submit explicit queries to the optional provider. "
    "Code checks storage, references and budgets only; it does not validate semantic quality."
)
