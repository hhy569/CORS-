import httpx
import asyncio

async def main():
    with open("alive_edu.txt","r",encoding="utf-8") as f:
        urls = [i.strip() for i in f if i.strip()]

    vuln = []
    headers = {"Origin":"https://evil.com"}
    async with httpx.AsyncClient(verify=False,timeout=8) as client:
        for u in urls:
            try:
                r = await client.get(u,headers=headers)
                acao = r.headers.get("access-control-allow-origin","")
                print(f"[{r.status_code}] {u} | ACAO: {acao}")

                if acao == "*" or acao == "https://evil.com":
                    print(f"[+ CORS 漏洞] {u}")
                    vuln.append(u)

            except Exception as e:
                continue
if __name__ == "__main__":
    asyncio.run(main())