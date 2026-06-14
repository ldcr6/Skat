# -*- coding: utf-8 -*-
"""Focused test: learning_path (long), assessment answer turn."""
import asyncio
import json
import uuid

import websockets

WS = "ws://localhost:8002/api/v1/ws"


def short(s, n=1400):
    s = s or ""
    return s if len(s) <= n else s[:n] + "…"


async def run_turn(ws, capability, content, config, session_id, *, overall=200):
    await ws.send(json.dumps({
        "type": "message", "capability": capability, "content": content,
        "session_id": session_id, "language": "zh", "config": config or {},
    }))
    print(f"\n===== {capability} :: '{content}' (session={session_id}) =====")
    parts = []
    loop = asyncio.get_event_loop()
    start = loop.time()
    while True:
        rem = overall - (loop.time() - start)
        if rem <= 0:
            print("  [TIMEOUT]"); break
        try:
            raw = await asyncio.wait_for(ws.recv(), timeout=min(120, rem))
        except asyncio.TimeoutError:
            print("  [idle stop]"); break
        ev = json.loads(raw)
        if ev.get("type") == "pong":
            continue
        et = ev.get("type"); meta = ev.get("metadata") or {}
        st = meta.get("status"); c = ev.get("content") or ""
        if et == "agent_status":
            try:
                a = json.loads(c)
                print(f"  [agent_status] {a.get('agent')} {a.get('status')} {a.get('message','')[:50]}")
            except Exception:
                pass
        else:
            print(f"  [{et}] status={st} len={len(c)}")
            if c and et in ("result", "responding", "response", "message", "done"):
                parts.append(c)
        if meta.get("turn_terminal"):
            print(f"  [TERMINAL status={st}]"); break
    return "\n".join(parts)


async def main():
    # ping_interval=None disables client keepalive so a long-running turn
    # is not killed mid-flight (mirrors the browser's app-level ping/pong).
    async with websockets.connect(WS, max_size=None, ping_interval=None) as ws:
        sid = f"test-lp-{uuid.uuid4().hex[:8]}"
        lp = await run_turn(ws, "learning_path", "依据我的学生画像，规划学习路径",
                            {"goal": "成为后端开发工程师", "max_nodes": 4}, sid, overall=180)
        print("\n--- LP RESPONSE ---")
        print(short(lp))
        print("\n--- LP resource markers ---")
        for label, needle in [("github", "github.com"), ("文档", "文档"),
                              ("youtube", "youtube"), ("bilibili", "bilibili")]:
            print(f"  {label}: {'YES' if needle in lp else 'no'}")

        # assessment: q-turn then answer-turn (new message, same session)
        asid = f"test-as-{uuid.uuid4().hex[:8]}"
        q = await run_turn(ws, "assessment", "测评我的 Python 基础",
                           {"topic": "Python"}, asid, overall=120)
        print("\n--- ASSESS Q RESPONSE ---"); print(short(q, 700))
        ans = await run_turn(ws, "assessment",
                             "1. 列表可变元组不可变\n2. 用def\n3. for循环\n4. try except\n5. import",
                             {}, asid, overall=120)
        print("\n--- ASSESS EVAL RESPONSE ---"); print(short(ans, 900))


asyncio.run(main())
