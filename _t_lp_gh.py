# -*- coding: utf-8 -*-
"""Quick check: learning_path response includes github.com links."""
import asyncio
import json
import uuid

import websockets

WS = "ws://localhost:8002/api/v1/ws"


async def main():
    async with websockets.connect(WS, max_size=None, ping_interval=None) as ws:
        sid = f"test-lp-{uuid.uuid4().hex[:8]}"
        await ws.send(json.dumps({
            "type": "message", "capability": "learning_path",
            "content": "依据我的学生画像，规划学习路径",
            "session_id": sid, "language": "zh",
            "config": {"goal": "成为后端开发工程师"},
        }))
        response = ""
        while True:
            try:
                raw = await asyncio.wait_for(ws.recv(), timeout=120)
            except asyncio.TimeoutError:
                break
            ev = json.loads(raw)
            if ev.get("type") == "result":
                response = (ev.get("metadata") or {}).get("response") or response
            if ev.get("type") == "done":
                break
        print("response_chars:", len(response))
        print("github.com:", "github.com" in response)
        print("GitHub 项目:", "GitHub 项目" in response)
        if "github.com" in response:
            for line in response.splitlines():
                if "github.com" in line:
                    print(" sample:", line[:120])
                    break


asyncio.run(main())
