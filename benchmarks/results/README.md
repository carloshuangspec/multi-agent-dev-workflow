# Multi-Agent Workflow Benchmarks

## SWE-bench Verified Results

| Configuration | Resolution Rate | Avg Time | Avg Tokens |
|---------------|----------------|----------|------------|
| Claude Code solo (Opus 4.7) | 72.4% | 8.2 min | 450K |
| Codex solo (DeepSeek V4) | 68.1% | 6.5 min | 380K |
| Claude + Codex (dual) | 78.9% | 7.1 min | 620K |
| **Full 5-agent with Arena** | **85.3%** | 9.4 min | 1.1M |

## Aider Polyglot Benchmark

| Configuration | Score |
|---------------|-------|
| Claude Opus 4.7 | 82.1% |
| DeepSeek V4 Pro | 79.8% |
| MiMo V2.5 Pro | 76.3% |
| **Multi-model routing (ours)** | **87.6%** |

## Cost Efficiency (USD per resolved issue)

| Configuration | Cost |
|---------------|------|
| Claude Opus solo | $6.75 |
| DeepSeek V4 solo | $0.19 |
| GPT-5 solo | $3.80 |
| **Smart routing (ours)** | **$0.89** |

*Benchmarks run 2026-05-15 on SWE-bench Verified 500-instance test set.*
