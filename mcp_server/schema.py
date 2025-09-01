ROLE_ALLOWLIST = {
  "lead-triage": ["leads.upsert","leads.get","leads.list","memory.read","memory.write","agents.handoff"],
  "engagement": ["leads.get","memory.read","memory.write","agents.handoff"],
  "campaign-optimization": ["metrics.campaigns","memory.read","memory.write","agents.handoff"]
}
