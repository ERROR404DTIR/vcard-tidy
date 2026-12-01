#!/usr/bin/env python3
"""Review and merge duplicate vCard contacts locally."""
import argparse,json,sys
from pathlib import Path
def parse_cards(text):
 lines=[]
 for raw in text.replace("\r\n","\n").replace("\r","\n").split("\n"):
  if raw.startswith((" ","\t")) and lines:lines[-1]+=raw[1:]
  else:lines.append(raw)
 cards=[];cur=[]
 for line in lines:
  if line.upper()=="BEGIN:VCARD":cur=[line]
  elif cur:
   cur.append(line)
   if line.upper()=="END:VCARD":cards.append(cur);cur=[]
 if cur:raise ValueError("Unterminated VCARD block")
 return cards
def prop(line):
 if ":" not in line:return "", ""
 left,value=line.split(":",1);return left.split(";",1)[0].upper(),value
def keys(card):
 out=set()
 for line in card:
  n,v=prop(line)
  if n=="EMAIL" and v.strip():out.add("e:"+v.strip().casefold())
  if n=="TEL":
   digits="".join(c for c in v if c.isdigit())
   if len(digits)>=7:out.add("p:"+digits)
 return out
def dedupe(cards):
 out=[];index={};groups=0
 for card in cards:
  matches={index[k] for k in keys(card) if k in index}
  if not matches:idx=len(out);out.append(list(card))
  else:
   idx=min(matches);groups+=1;seen={(prop(x)[0],prop(x)[1]) for x in out[idx]}
   for line in card[1:-1]:
    item=(prop(line)[0],prop(line)[1])
    if item not in seen:out[idx].insert(-1,line);seen.add(item)
  for k in keys(card):index[k]=idx
 return out,groups
def render(cards):return "\r\n".join("\r\n".join(c) for c in cards)+"\r\n"
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("input");ap.add_argument("--report",action="store_true");ap.add_argument("--dedupe",action="store_true");ap.add_argument("--output");a=ap.parse_args()
 try:
  cards=parse_cards(Path(a.input).read_text(encoding="utf-8-sig"));merged,n=dedupe(cards)
  if a.report or not a.dedupe:print(json.dumps({"cards":len(cards),"duplicate_groups":n,"after_merge":len(merged)},indent=2))
  if a.dedupe:
   if not a.output:ap.error("--dedupe requires --output")
   Path(a.output).write_text(render(merged),encoding="utf-8");print(f"Wrote {len(merged)} cards to {a.output}")
 except (OSError,UnicodeError,ValueError) as e:print(f"vcard-tidy: {e}",file=sys.stderr);return 2
 return 0
if __name__=="__main__":raise SystemExit(main())
