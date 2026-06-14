# -*- coding: utf-8 -*-
import asyncio, time
from skat.services.github_resources import search_github_repos, _get_github_token

KWS = ["数据结构基础", "树与图", "算法复杂度", "数据库", "网络编程",
       "操作系统", "Web框架", "缓存"]

async def with_sem(sem, kw):
    async with sem:
        return await search_github_repos(kw, max_repos=3)

async def main():
    print("token:", bool(_get_github_token()), flush=True)
    for limit in (8, 3, 2):
        sem = asyncio.Semaphore(limit)
        t0 = time.time()
        res = await asyncio.gather(*(with_sem(sem, k) for k in KWS))
        got = sum(1 for r in res if r)
        print(f"concurrency={limit}: {time.time()-t0:.1f}s, nodes_with_repos={got}/{len(KWS)}", flush=True)

asyncio.run(main())
