"""Multi-model router: selects optimal model per task type based on benchmarks."""

from dataclasses import dataclass
from enum import Enum
from typing import Optional

class TaskType(Enum):
    REASONING = "reasoning"       # Architecture, planning, debugging
    CODE_GEN = "code_gen"         # Implementation, refactoring
    MULTIMODAL = "multimodal"     # Image, audio, video processing
    TOOL_USE = "tool_use"         # Shell, git, file operations
    LONG_CTX = "long_ctx"         # 100K+ token context analysis

class Model(Enum):
    CLAUDE_OPUS = "claude-opus-4-7"
    CLAUDE_SONNET = "claude-sonnet-4-6"
    DEEPSEEK_V4 = "deepseek-v4-pro"
    MIMO_V25 = "mimo-v2.5"
    GPT_5 = "gpt-5"

# Routing table based on benchmark results (SWE-bench, Aider, LiveCodeBench)
ROUTING_TABLE = {
    TaskType.REASONING: [Model.CLAUDE_OPUS, Model.DEEPSEEK_V4],
    TaskType.CODE_GEN: [Model.DEEPSEEK_V4, Model.CLAUDE_SONNET, Model.MIMO_V25],
    TaskType.MULTIMODAL: [Model.MIMO_V25, Model.GPT_5],
    TaskType.TOOL_USE: [Model.CLAUDE_SONNET, Model.CLAUDE_OPUS],
    TaskType.LONG_CTX: [Model.MIMO_V25, Model.CLAUDE_OPUS],
}

# Cost per 1M tokens (input/output blended, USD)
MODEL_COST = {
    Model.CLAUDE_OPUS: 15.00,
    Model.CLAUDE_SONNET: 3.00,
    Model.DEEPSEEK_V4: 0.50,
    Model.MIMO_V25: 0.30,
    Model.GPT_5: 10.00,
}

@dataclass
class RouteDecision:
    model: Model
    fallback: Optional[Model]
    estimated_cost: float
    reasoning: str

def route(task_type: TaskType, budget_tier: str = "max") -> RouteDecision:
    """Select optimal model for task, falling back on cost/availability."""
    candidates = ROUTING_TABLE[task_type]
    primary = candidates[0]
    fallback = candidates[1] if len(candidates) > 1 else None

    cost = MODEL_COST[primary]
    if budget_tier == "max":
        pass  # Use primary regardless
    elif budget_tier == "pro":
        if cost > 5.0:
            primary, fallback = fallback, primary
            cost = MODEL_COST.get(primary, 0)

    return RouteDecision(
        model=primary,
        fallback=fallback,
        estimated_cost=cost,
        reasoning=f"Selected {primary.value} for {task_type.value} (tier={budget_tier})"
    )

def estimate_tokens(task_desc: str) -> int:
    """Rough token estimator for budgeting."""
    word_count = len(task_desc.split())
    return word_count * 3  # Approx 3 tokens per word with tool use overhead
