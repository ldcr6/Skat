# -*- coding: utf-8 -*-
"""Validate (1) learning_path GitHub repos populate, (2) assessment
start->answer (new message) full loop, over the live backend WS."""
import asyncio
import json
import uuid

import websockets

WS = "ws://localhost:8002/api/v1/ws"


def short(s, n=400):
    s = (s or "").replace("\n", " ")
    return s if len(s) <= n else s[:n] + "…"


async def run_turn(ws, capability, content, config, *, session_id=None,
                   idle_timeout=120, overall_timeout=300):
    sid = session_id or f"test-{capability}-{uuid.uuid4().hex[:8]}"
    await ws.send(json.dumps({
        "type": "message", "capability": capability, "content": content,
        "session_id": sid, "language": "zh", "config": config or {},
    }))
    print(f"\n===== {capability} :: '{short(content,50)}' =====")
    response = ""
    loop = asyncio.get_event_loop()
    start = loop.time()
    while True:
        remaining = overall_timeout - (loop.time() - start)
        if remaining <= 0:
            print("  [TIMEOUT]"); break
        try:
            raw = await asyncio.wait_for(ws.recv(), timeout=min(idle_timeout, remaining))
        except asyncio.TimeoutError:
            print("  [idle]"); break
        ev = json.loads(raw)
        et = ev.get("type")
        if et == "pong":
            continue
        meta = ev.get("metadata") or {}
        if et == "agent_status":
            try:
                a = json.loads(ev.get("content") or "{}")
                print(f"  [status] {a.get('agent')} {a.get('status')} {short(a.get('message'),50)}")
            except Exception:
                pass
        elif et == "result":
            response = meta.get("response") or response
            print(f"  [result] chars={len(response)}")
        elif et == "error":
            print(f"  [ERROR] {short(ev.get('content'),100)}")
        elif et == "done":
            print(f"  [done] {meta.get('status')}")
            break
    return response, sid


async def main():
    async with websockets.connect(WS, max_size=None, ping_interval=None) as ws:
        # Learning path — confirm GitHub repos now populate
        lp, _ = await run_turn(ws, "learning_path",
                               "依据我的学生画像，规划学习路径",
                               {"goal": "成为后端开发工程师"})
        print("  github.com present:", "github.com" in (lp or ""))
        print("  代码/GitHub section:", "GitHub 项目" in (lp or ""))

        # Assessment — start (questions) then answer as a NEW message
        sid = f"test-assess-{uuid.uuid4().hex[:8]}"
        q, _ = await run_turn(ws, "assessment",
                              "请就《Python》对我进行综合测评，依据我的学生画像出题。",
                              {"topic": "Python"}, session_id=sid)
        print("  questions present:", "综合测评" in (q or ""))
        rep, _ = await run_turn(ws, "assessment",
                                "1. B\n2. pop\n3. 哈希表,O(1)\n4. C\n5. 哈希表",
                                {}, session_id=sid)
        print("  report present:", "测评报告" in (rep or ""), "chars=", len(rep or ""))
        print("--- report tail ---")
        print(short(rep, 400))


asyncio.run(main())
