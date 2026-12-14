import asyncio, edge_tts
L=[('v1.mp3','en-US-AriaNeural','Okay Max. Poppy Pop. Swap the flowers, make a line of three.'),
('v2.mp3','en-US-GuyNeural','Easy. Watch this. Whoa, combo! That boss is going down.'),
('v3.mp3','en-US-AriaNeural','Nope, my score is higher. Let us see who cannot stop playing.')]
async def m():
    for f,v,t in L: await edge_tts.Communicate(t,v,rate='+8%').save(f)
asyncio.run(m())
