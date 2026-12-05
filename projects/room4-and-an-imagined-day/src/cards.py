import sys, textwrap
from PIL import Image, ImageDraw, ImageFont
W,H=1920,1080; NAVY=(24,38,64); WHITE=(255,255,255); PALE=(190,215,235); AMBER=(240,170,90)
I="/usr/share/fonts/opentype/inter/"
def f(n,s): return ImageFont.truetype(I+n,s)
FK=f("Inter-SemiBold.otf",30); FT=f("Inter-Bold.otf",72); FB=f("Inter-Regular.otf",40); FS=f("Inter-Regular.otf",28)
TAG="AI-generated video and voices · fictional people, places and figures · work in progress"
CARDS={
"00_intro":("EXPERIMENTS IN AI VOICE AND VIDEO","Room 4 and an imagined day",
 ["These clips were made with AI voice and video tools for a session with senior nursing leaders on how to adopt AI safely.",
  "They aren't polished. They're shared to show what we're trying, what works, and where it still breaks."]),
"01_why":("WHY WE MADE THEM","Start with the work, not the tool",
 ["The session asked one question: how can a team tell whether AI would really help?",
  "We used short scenes to show a method in action, so leaders could see it rather than just hear about it."]),
"02_how":("HOW THEY WERE MADE","Every person, place and number is invented",
 ["Pictures and motion clips were generated with AI. Voices are ElevenLabs voices: a fictional cast, plus an AI version of my own voice as narrator.",
  "Maps, numbers and captions were added in the edit, because AI-generated text in pictures is unreliable."]),
"10_room4":("PART 1","Room 4: a worked example",
 ["A clinic moves room, and some patients turn up at a locked door. Should AI handle the calls?",
  "Three short films walk through five discovery steps, ending with a choice between options, including ones that don't use AI."]),
"19_result":("WHAT HAPPENED NEXT","The room voted, then saw the last row",
 ["Review time per 100 invented letters: 70 minutes with the checklist, 95 minutes with the AI check on top.",
  "The AI layer found three more problems, but it raised more false alarms and took longer. Evidence decides whether it earns its place."]),
"20_day":("PART 2","An imagined day",
 ["Five short scenes imagine an assistant supporting nursing work: a discharge, a research check, a patient's call, and planning for winter.",
  "They are speculative, not planned or available. In each one, a person makes the call."]),
"90_close":("STILL EXPERIMENTING","Imperfect on purpose",
 ["Some voices drift, some motion is odd, and the timing isn't always right. That's part of what we're learning.",
  "Building these taught us more about AI voice and video than reading about it would have. Thanks for watching."]),
}
def wrap(d,t,fn,maxw):
    out=[];line=""
    for w in t.split():
        tr=(line+" "+w).strip()
        if d.textlength(tr,font=fn)>maxw and line: out.append(line); line=w
        else: line=tr
    out.append(line); return out
for k,(kick,title,paras) in CARDS.items():
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im); x=200; y=250
    d.text((x,y),kick,font=FK,fill=AMBER); y+=60
    d.text((x,y),title,font=FT,fill=WHITE); y+=130
    for p in paras:
        for l in wrap(d,p,FB,1480): d.text((x,y),l,font=FB,fill=PALE); y+=58
        y+=30
    tw=d.textlength(TAG,font=FS); d.text(((W-tw)/2,H-90),TAG,font=FS,fill=(150,170,195))
    im.save(f"/home/user/build/cards/{k}.png")
    words=sum(len(p.split()) for p in paras)+len(title.split())
    print(k, round(3+words/3.2,1))
