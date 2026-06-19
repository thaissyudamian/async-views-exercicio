import asyncio
import httpx
from django.http import HttpResponse

async def http_call_async():
    for i in range(1, 6):
        await asyncio.sleep(1)
        print(f"async call: {i}")
    async with httpx.AsyncClient() as client:
        response = await client.get("https://www.example.com/")
        print(f"status code: {response.status_code}")

async def async_view(request):
    loop = asyncio.get_event_loop()
    loop.create_task(http_call_async())
    return HttpResponse("Non-blocking HTTP request")
        
