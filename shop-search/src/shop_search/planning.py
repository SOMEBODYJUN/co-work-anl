"""The workflow handoff is guidance for an AI, not a generated query plan."""


NEXT_ACTION = (
    "The AI should first read the complete workflow via `shop-search workflow` or MCP `get_research_workflow`, then interpret the need, research the category, choose searches, "
    "read original sources, discover and compare candidates, investigate counter-evidence, "
    "and record evidence, unresolved questions and its own assessment. "
    "Check the configured search API with `shop-search doctor` or MCP `get_search_status`. "
    "Submit explicit queries and inspect actual provider calls and coverage. Label any host-tool searches separately. "
    "Code checks storage, references and budgets only; it does not validate semantic quality."
)
