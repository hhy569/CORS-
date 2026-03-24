import httpx
import asyncio

async def main():
    with open("alive_edu.txt","r",encoding="utf-8") as f:
        urls = [i.strip() for i in f if i.strip()]

    vuln = []
    async with httpx.AsyncClient(verify=False,timeout=8) as client:
        for u in urls:
            try:
                r = await client.get(u)
                xo = r.headers.get("x-frame-options","").lower()
                print(f"[{r.status_code}] {u} | X-Frame-Options: {xo}")

                if "deny" not in xo and "sameorigin" not in xo:
                    print(f"[+ 漏洞] 点击劫持可利用: {u}")
                    vuln.append(u)

            except Exception as e:
                continue
if __name__ == "__main__":
    asyncio.run(main())