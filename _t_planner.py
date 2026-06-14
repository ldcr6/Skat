# -*- coding: utf-8 -*-
"""Isolate PathPlanner.plan latency / hang."""
import asyncio
import sys
import time


async def main():
    from skat.agents.path.planner import PathPlanner
    from skat.core.agentic.usage import UsageTracker

    planner = PathPlanner(language="zh")
    usage = UsageTracker()
    print("model:", planner.get_model(), flush=True)
    t0 = time.time()
    try:
        nodes = await asyncio.wait_for(
            planner.plan(
                goal="成为后端开发工程师",
                profile_text="大三 计算机 考研 薄弱:数据结构",
                knowledge_bases=[],
                usage=usage,
            ),
            timeout=90,
        )
        print(f"OK in {time.time()-t0:.1f}s, nodes={len(nodes)}", flush=True)
        for n in nodes[:3]:
            print("  -", n.get("title"), n.get("estimated_days"), flush=True)
    except asyncio.TimeoutError:
        print(f"TIMEOUT after {time.time()-t0:.1f}s", flush=True)
    except Exception as e:
        print(f"ERROR after {time.time()-t0:.1f}s: {type(e).__name__}: {e}", flush=True)


asyncio.run(main())
