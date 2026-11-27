# Outside Claude Code

The transcribing skills name Claude Code's tools and models. This file says what to use
in their place in another agent. Trust your own tool list over this table where the two
disagree.

## Where the skills are

`C`, `S` and `M` are folders of skills. A skill's folder is the one its SKILL.md is in,
and the four `transcribing-*` folders always sit side by side, so the core is
`../transcribing-archive-core` from any of the others. Resolve these to absolute paths
once and use those in every command and every brief.

## What the skills say, and what it means

| In the skills | Means | Codex | Gemini CLI |
|---|---|---|---|
| a reading agent, `general-purpose` | a subagent with a clean context that can read images, write files and run a shell command | `spawn_agent` with `fork_turns: "none"` (needs `multi_agent = true` under `[features]` in `~/.codex/config.toml`) | `invoke_agent` with `agent_name: "generalist"` |
| `sonnet` | the fast mid-tier model: enough for printed forms filled in a clear hand | a mid-tier model from your spawn list | the Flash-class model |
| `opus` | the strongest model you have: for скоропис and other hard hands | the strongest model from your spawn list | the Pro-class model |
| the Read tool | your tool for opening a file; it must show an image as an image | `view_image` for scans and crops | `read_file` |
| the Write tool | your tool for creating a file | `apply_patch` | `write_file` |
| send it back to the same agent, `SendMessage`, keep the agent's id | continue the subagent that read the chunk, so it still has the scans in context | `followup_task` | a new `invoke_agent` whose prompt holds the chunk file's path and the letters you saw |
| at most five at a time | how many subagents run at once | the same, if your limits allow | the same |

When you fill a brief for a reading agent, replace the tool names in it with your own:
the agent that receives the brief has not read this file.

## If you cannot start subagents

Read the chunks yourself, one at a time, and treat each as a job of its own: read the
brief again, read the chunk, write its chunk file, and only then open the next chunk. Do
the check on full-size crops after all the chunks are written, not while reading, so
that you look at each place twice. Tell the user that the book was read in one context:
the second look is weaker than a check by a separate reader.

## What was measured, and what was not

Every figure in these skills (words wrong per spread, tokens per spread, how many
chunks had to be sent back) was measured with Claude models. Nothing has been measured
with other models. Before a long run with another model, read one spread, have the user
compare it with the scan, and tell them how many marked and unmarked readings they
corrected: that is the only honest estimate of what the rest of the book will need.
