# Rohauszug – karpathy/autoresearch

- Original: https://github.com/karpathy/autoresearch (Dateien README.md und program.md, Branch master)
- Abgerufen: 2026-12-21
- Art: gekürzte, wörtliche Auszüge aus dem README und aus der Agenten-Anweisung program.md; kein vollständiger Seitenspiegel
- Schreibweise: Hervorhebungen, Code-Auszeichnungen und Links entfernt; Wortlaut und Zeichensetzung beibehalten

## Teil 1: README

### idea

> The idea: give an AI agent a small but real LLM training setup and let it experiment autonomously overnight. It modifies the code, trains for 5 minutes, checks if the result improved, keeps or discards, and repeats. You wake up in the morning to a log of experiments and (hopefully) a better model. The training code here is a simplified single-GPU implementation of nanochat. The core idea is that you're not touching any of the Python files like you normally would as a researcher. Instead, you are programming the program.md Markdown files that provide context to the AI agents and set up your autonomous research org.

### how-it-works

> train.py — the single file the agent edits. Contains the full GPT model, optimizer (Muon + AdamW), and training loop. Everything is fair game: architecture, hyperparameters, optimizer, batch size, etc. This file is edited and iterated on by the agent.

> program.md — baseline instructions for one agent. Point your agent here and let it go. This file is edited and iterated on by the human.

> By design, training runs for a fixed 5-minute time budget (wall clock, excluding startup/compilation), regardless of the details of your compute. The metric is val_bpb (validation bits per byte) — lower is better, and vocab-size-independent so architectural changes are fairly compared.

### design-choices

> Single file to modify. The agent only touches train.py. This keeps the scope manageable and diffs reviewable.

> Fixed time budget. Training always runs for exactly 5 minutes, regardless of your specific platform. This means you can expect approx 12 experiments/hour and approx 100 experiments while you sleep.

## Teil 2: Agenten-Anweisung program.md

### budget

> Each experiment runs on a single GPU. The training script runs for a fixed time budget of 5 minutes (wall clock training time, excluding startup/compilation).

### cannot-modify

> Modify prepare.py. It is read-only. It contains the fixed evaluation, data loading, tokenizer, and training constants (time budget, sequence length, etc).

> Modify the evaluation harness. The evaluate_bpb function in prepare.py is the ground truth metric.

### goal

> The goal is simple: get the lowest val_bpb. Since the time budget is fixed, you don't need to worry about training time — it's always 5 minutes.

### keep-or-discard

> If val_bpb improved (lower), you "advance" the branch, keeping the git commit

> If val_bpb is equal or worse, you git reset back to where you started

> The idea is that you are a completely autonomous researcher trying things out. If they work, keep. If they don't, discard.

### never-stop

> NEVER STOP: Once the experiment loop has begun (after the initial setup), do NOT pause to ask the human if you should continue. Do NOT ask "should I keep going?" or "is this a good stopping point?". The human might be asleep, or gone from a computer and expects you to continue working indefinitely until you are manually stopped. You are autonomous.
