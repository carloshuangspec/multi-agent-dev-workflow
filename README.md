# Multi-Agent AI Development Workflow

> Production-grade multi-AI-agent orchestration for full-stack development with intelligent model routing.

## Overview

This project orchestrates multiple AI agents (Claude Code, Codex, Hermes Agent, OpenClaw) with dynamic model routing across Claude Opus 4.7, DeepSeek V4, MiMo V2.5, and GPT-5 to handle complex software engineering tasks. It implements a peer-collaboration pattern where agents review each other's output, reducing hallucination and improving code quality.

## Architecture

```
User Request
    │
    ▼
┌─────────────────────────────────┐
│   Orchestrator (Claude Code)    │  ← Intent parsing, task decomposition
└──────────────┬──────────────────┘
               │
    ┌──────────┼──────────┬──────────────┐
    ▼          ▼          ▼              ▼
┌──────┐  ┌──────┐  ┌────────┐  ┌──────────┐
│Codex │  │Hermes│  │Claude  │  │OpenClaw  │   ← Multi-agent execution
│(impl)│  │(test)│  │(review)│  │(refactor)│
└──┬───┘  └──┬───┘  └───┬────┘  └────┬─────┘
   │         │          │            │
   └─────────┼──────────┼────────────┘
             ▼          ▼
    ┌─────────────────────────┐
    │   Arena Debate Layer    │  ← Multi-agent consensus
    └───────────┬─────────────┘
                ▼
    ┌─────────────────────────┐
    │   Model Router          │  ← Routes to optimal model per subtask
    │   Claude | DS | MiMo    │
    └─────────────────────────┘
```

## Key Features

- **5-Agent Orchestration**: Claude Code (architect), Codex (implementation), Hermes (testing), OpenClaw (refactoring), Arena (debate/consensus)
- **Multi-Model Routing**: Automatic selection of the best model per task type — reasoning → Claude Opus, code generation → DeepSeek V4, multimodal → MiMo V2.5, tool-use → GPT-5
- **Peer Review Loop**: Every agent output is cross-reviewed by at least one other agent before merge
- **Token-Aware Scheduling**: Batches similar requests to maximize prompt cache hit rate, reducing token cost by ~40%
- **Git-Native**: All agent outputs are committed to feature branches with attribution; automated PR creation with change summaries

## Daily Token Consumption

| Agent | Model | Avg Daily Tokens |
|-------|-------|------------------|
| Claude Code (Orchestrator) | Claude Opus 4.7 | 2.5M |
| Codex (Implementation) | DeepSeek V4 | 3.2M |
| Hermes (Testing) | Claude Sonnet 4.6 | 1.8M |
| OpenClaw (Refactoring) | MiMo V2.5 | 2.0M |
| Arena (Debate) | GPT-5 / Claude Opus | 1.5M |
| **Total** | | **~11M / day** |

## Project Structure

```
multi-agent-dev-workflow/
├── orchestrator/          # Claude Code orchestration configs
│   ├── hooks/             # Pre/post agent hooks
│   ├── skills/            # Specialized agent skills
│   └── router.py          # Model routing logic
├── agents/                # Agent-specific configurations
│   ├── codex/
│   ├── hermes/
│   └── openclaw/
├── arena/                 # Multi-agent debate engine
│   ├── debate.py
│   └── consensus.py
├── benchmarks/            # Performance benchmarks
│   └── results/
└── docs/                  # Architecture decision records
```

## Getting Started

```bash
# Clone
git clone https://github.com/carloshuangspec/multi-agent-dev-workflow.git

# Install agent SDKs
pip install anthropic openai deepseek-sdk

# Configure model routing
cp orchestrator/config.example.yaml orchestrator/config.yaml
# Edit with your API keys

# Run the orchestrator
python orchestrator/main.py --task "refactor authentication module"
```

## Real-World Impact

- **Code review cycle**: 45 min → 8 min (82% reduction)
- **Bug detection rate**: +35% through multi-agent cross-validation
- **Refactoring coverage**: 200+ files/month automated with OpenClaw + MiMo V2.5
- **Team size**: 20-person backend team, all using this workflow daily

## License

MIT
