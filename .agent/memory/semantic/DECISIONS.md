# Major Decisions

<!-- Template for new entries:
## YYYY-MM-DD: <Decision title>
**Decision:** <What was decided>
**Rationale:** <Why this choice>
**Alternatives considered:** <What else was evaluated>
**Status:** Active | Superseded | Revisit after <event>
-->

## 2026-04-26: Initial agentic stack setup
**Decision:** Use flat markdown + JSONL files for memory, not a vector database
**Rationale:** Simpler to inspect, version-control, and debug. A weighted salience formula performs comparably for single-user usage.
**Alternatives considered:** ChromaDB (too heavy), Pinecone (external dependency), SQLite (harder to read raw)
**Status:** Active, revisit after 500+ episodic entries
