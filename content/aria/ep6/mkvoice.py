import asyncio, edge_tts
L=[('v1.mp3','en-US-GuyNeural','Aria! I just found a game on my iPhone and my watch. Wait, what is this?'),
('v2.mp3','en-US-AriaNeural','STAR Ace. One tiny ship. Four giant bosses.'),
('v3.mp3','en-US-GuyNeural','Okay, I need to survive sixty seconds. Watch me.'),
('v4.mp3','en-US-AriaNeural','Download it free, and beat the boss before Max does.')]
async def m():
    for f,v,t in L: await edge_tts.Communicate(t,v,rate='+8%').save(f)
asyncio.run(m())
