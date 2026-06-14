# -*- coding: utf-8 -*-
import asyncio
import time


async def main():
    from skat.services.github_resources import search_learning_resources, _get_github_token
    tok = _get_github_token()
    print("token present:", bool(tok), "len:", len(tok), flush=True)
    t0 = time.time()
    try:
        r = await asyncio.wait_for(search_learning_resources("数据结构", max_repos=3), timeout=30)
        print(f"single OK in {time.time()-t0:.1f}s repos={len(r['repos'])} docs={len(r['docs'])} videos={len(r['videos'])}", flush=True)
        for x in r["repos"]:
            print("  repo:", x["name"], x["stars"], flush=True)
    except asyncio.TimeoutError:
        print(f"single TIMEOUT {time.time()-t0:.1f}s", flush=True)
    except Exception as e:
        print(f"single ERROR {type(e).__name__}: {e}", flush=True)

    # concurrent like _attach_resources (11 nodes)
    kws = ["数据结构基础", "树与图", "算法复杂度", "数据库", "网络编程",
           "操作系统", "Web框架", "缓存", "消息队列", "微服务", "部署运维"]
    t0 = time.time()
    try:
        res = await asyncio.wait_for(
            asyncio.gather(*(search_learning_resources(k, max_repos=3) for k in kws)),
            timeout=60,
        )
        print(f"concurrent OK in {time.time()-t0:.1f}s for {len(res)} nodes", flush=True)
    except asyncio.TimeoutError:
        print(f"concurrent TIMEOUT {time.time()-t0:.1f}s", flush=True)
    except Exception as e:
        print(f"concurrent ERROR {type(e).__name__}: {e}", flush=True)


asyncio.run(main())
