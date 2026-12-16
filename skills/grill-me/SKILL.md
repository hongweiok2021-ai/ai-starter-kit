---
name: grill-me
description: "Relentless design-tree interview to sharpen any plan, feature, or decision until we reach a shared understanding (100% faithful to Matt Pocock / Antigravity /grill-me, self-contained for Claude Code, Codex, and Factory Droid). Use whenever the user invokes /grill-me, $grill-me, or asks to stress-test / interview relentlessly / 深度拷问 a plan or design before acting."
user_invocable: true
version: "2.0.0"
---

# Grill Me — Relentless Design-Tree Interview

> 100% 还原原版 `grill-me` / `grilling`（Matt Pocock / Antigravity）核心机制，单文件自包含，通用于 Claude Code、Codex 与 Factory Droid（去掉依赖特定工具的拆包转发与弹窗强绑定）。

## Core Mechanism (100% Faithful to Original)

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so (respond in the user's language, default Chinese):

```markdown
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" (or "行 / 同意") accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, codebase, docs, tools, etc.), dispatch a sub-agent with a fresh context window to find it (or inspect directly if the current runtime has no sub-agent tool); don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Cross-Tool Adaptations (Claude Code / Codex / Droid)

1. **No tool-specific UI dependency**: In text-based clients (Codex, Claude Code CLI, Factory Droid), always render every round cleanly with the exact `❓ **Q1**` / `➡️` Markdown format above rather than assuming an Antigravity-only modal widget.
2. **Self-contained entry**: All `grilling` logic lives directly in this file — never delegate to a separate `grilling` skill name.
3. **Final alignment summary**: Once the frontier is empty, summarize all settled decisions in a compact Markdown table (Decision / Settled Choice / Out of Scope) and wait for explicit confirmation before writing code or modifying files.
