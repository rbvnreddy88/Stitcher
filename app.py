from fastapi import FastAPI
from stitcher import AgribotStitcher

app = FastAPI()

@app.post("/agri-chat")
async def handle_farm_query(uid: str, location: str, query: str):
    # 1. Attempt to resume the farm project
    bot = AgribotStitcher.recover_from_disk(uid)
    
    # 2. If new user, initialize with defaults
    if not bot:
        bot = AgribotStitcher(uid, "Turmeric", "Small-hold")
    
    # 3. Protocol: Stitch the context
    # Note how location is passed dynamically here
    final_context = bot.construct_payload(location, query)
    
    # 4. Save progress
    bot.persist_to_disk()
    
    return {
        "status": "Context Assembled",
        "llm_ready_prompt": final_context
    }