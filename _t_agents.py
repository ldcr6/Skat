# -*- coding: utf-8 -*-
"""Functional smoke test for profile / assessment / learning_path agents
against the running backend WebSocket (same path the browser uses)."""
import asyncio
import json
import uuid

import websockets

WS = "ws://localhost:8002/api/v1/ws"


def short(s, n=400):
    s = s or ""
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[:n] + "…"


async def run_turn(ws, capability, content, config, *, idle_reply=None,
                   idle_timeout=90, overall_timeout=300):
    sid = f"test-{capability}-{uuid.uuid4().hex[:8]}"
    await ws.send(json.dumps({
        "type": "message",
        "capability": capability,
        "content": content,
        "session_id": sid,
        "language": "zh",
        "config": config or {},
    }))
    print(f"\n===== {capability} :: '{short(content,60)}' (session={sid}) =====")
    turn_id = None
    response = ""
    replied = False
    loop = asyncio.get_event_loop()
    start = loop.time()
    while True:
        remaining = overall_timeout - (loop.time() - start)
        if remaining <= 0:
            print("  [TIMEOUT overall]")
            break
        try:
            raw = await asyncio.wait_for(ws.recv(), timeout=min(idle_timeout, remaining))
        except asyncio.TimeoutError:
            if idle_reply and not replied and turn_id:
                print(f"  [idle -> submit_user_reply] {short(idle_reply,60)}")
                await ws.send(json.dumps({
                    "type": "submit_user_reply",
                    "turn_id": turn_id,
                    "text": idle_reply,
                }))
                replied = True
                continue
            print("  [idle, stopping]")
            break
        ev = json.loads(raw)
        et = ev.get("type")
        if et == "pong":
            continue
        turn_id = ev.get("turn_id") or turn_id
        meta = ev.get("metadata") or {}
        content_s = ev.get("content") or ""
        if et == "agent_status":
            try:
                a = json.loads(content_s)
                print(f"  [agent_status] {a.get('agent')} {a.get('status')} {short(a.get('message'),50)}")
            except Exception:
                pass
        elif et == "result":
            response = meta.get("response") or response
            print(f"  [result] response_chars={len(response)}")
        elif et == "error":
            print(f"  [ERROR] {short(content_s,120)}")
        elif et == "done":
            print(f"  [done] status={meta.get('status')}")
        if et == "done":
            # let answer-turn replies happen before closing on terminal turns
            if idle_reply and not replied:
                continue
            break
    return {"turn_id": turn_id, "response": response}


async def main():
    # Clean any stale in-progress assessments so the smoke test is deterministic.
    try:
        from skat.services.assessment import get_assessment_store
        store = get_assessment_store()
        items = await store.list_assessments()
        for a in items:
            if a.status == "in_progress":
                await store.complete_assessment(
                    assessment_id=a.id, total_score=0, ability_json={},
                    weak_points=[], ai_analysis="(test cleanup)",
                )
        print(f"[setup] cleaned {sum(1 for a in items if a.status=='in_progress')} stale assessments")
    except Exception as e:
        print(f"[setup] cleanup skipped: {e}")

    async with websockets.connect(WS, max_size=None, ping_interval=None) as ws:
        # 1) PROFILE — form mode (what ProfileConfigPanel submits)
        prof = await run_turn(ws, "profile", "生成画像", {
            "mode": "manual", "step": 3,
            "grade": "大三", "major": "计算机科学",
            "goal": "考研", "target_school": "清华大学",
            "weak_subjects": ["数据结构"], "mastered_subjects": ["Python"],
            "languages": ["Python", "C++"],
        })
        print("--- PROFILE response ---")
        print(short(prof["response"], 500))

        # 2) ASSESSMENT — exact message the assessment page sends (start marker)
        asm = await run_turn(
            ws, "assessment",
            "请就《Python》对我进行综合测评，依据我的学生画像出题。",
            {"topic": "Python"},
            idle_reply="1. 列表可变元组不可变\n2. def 定义函数\n3. for 遍历\n4. try/except\n5. class 定义类",
        )
        print("--- ASSESSMENT response ---")
        print(short(asm["response"], 500))

        # 3) LEARNING PATH
        lp = await run_turn(
            ws, "learning_path",
            "依据我的学生画像，规划学习路径",
            {"goal": "成为后端开发工程师"},
        )
        print("--- LEARNING_PATH response ---")
        print(short(lp["response"], 900))

        r = lp["response"] or ""
        print("--- LEARNING_PATH resource markers ---")
        for label, needle in [("GitHub/代码", "github.com"), ("文档", "文档"),
                              ("思维导图", "思维导图"), ("视频", "youtube"),
                              ("bilibili", "bilibili")]:
            print(f"  {label}: {'YES' if needle in r else 'no'}")


asyncio.run(main())
