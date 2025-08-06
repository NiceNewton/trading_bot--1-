# utils/scheduler.py
import asyncio
from main import main

async def schedule_task(interval_seconds=300):
    while True:
        print("⏱ Executing strategy loop...")
        main()
        await asyncio.sleep(interval_seconds)

def run_scheduler():
    asyncio.run(schedule_task())
