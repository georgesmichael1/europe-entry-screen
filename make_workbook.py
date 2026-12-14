# -*- coding: utf-8 -*-
import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

HERE=os.path.dirname(os.path.abspath(__file__))
J=lambda n: json.load(open(os.path.join(HERE,n),encoding="utf-8"))
C=J("countries.json"); F=J("facts.json"); T=J("top5.json"); TE=J("tests.json"); R=J("routes.json"); B=J("breakers.json"); N=J("news.json")
INK="1B2430"; MUTED="6B7785"; HEAD="EEF1F4"; OK="2F855A"; WARN="B7791F"
thin=Side(style="thin",color="E2E7EC")
wb=Workbook(); wb.remove(wb.active)

def sheet(t):
    ws=wb.create_sheet(t); ws.sheet_view.showGridLines=False; return ws
def head(ws,row,cols,widths):
    for i,(c,w) in enumerate(zip(cols,widths),1):
        cell=ws.cell(row=row,column=i,value=c)
        cell.font=Font(bold=True,color=MUTED,size=9)
        cell.fill=PatternFill("solid",fgColor=HEAD)
        cell.alignment=Alignment(vertical="center")
        ws.column_dimensions[chr(64+i)].width=w
def body(ws,row,vals,wrap=True):
    for i,v in enumerate(vals,1):
        cell=ws.cell(row=row,column=i,value=v)
        cell.font=Font(size=10)
        cell.alignment=Alignment(vertical="top",wrap_text=wrap)
        cell.border=Border(bottom=thin)

# Cover
ws=sheet("Cover")
ws.column_dimensions["A"].width=26; ws.column_dimensions["B"].width=104
rows=[("Europe entry screen","Where a mid-size renewables IPP can get in, and how"),
 ("Compiled","14 December 2026"),("Markets screened",str(C["meta"]["screened"])),
 ("Enter","Spain, Greece, Poland"),("Watch","Italy, Portugal, Serbia, Romania, Turkey, Sweden, Finland, United Kingdom"),
 ("No",str(C["meta"]["verdicts"].get("no",0))+" markets"),
 ("Rule",C["meta"]["rule"]),
 ("Scores","r revenue, k connection, d development, x exit, each 1 to 3. Our judgement from the sourced facts, not published figures."),
 ("Figures",str(F["meta"]["count"])+" rows in facts.json, each with publisher, URL and check date. No row is our own sum."),
 ("Sheets","Screen, Top five, Greece, Tests, Routes, Cautions, News, Sources")]
r=1
for k,v in rows:
    ws.cell(row=r,column=1,value=k).font=Font(bold=True,size=10,color=MUTED)
    c=ws.cell(row=r,column=2,value=v); c.font=Font(size=11 if r<3 else 10); c.alignment=Alignment(wrap_text=True,vertical="top")
    if r==1: ws.cell(row=r,column=2).font=Font(size=16,bold=True,color=INK)
    r+=1

# Screen
ws=sheet("Screen")
head(ws,1,["Rank","Market","Verdict","The number","What it decides","Why","Source","Date","r","k","d","x"],[6,24,9,22,34,62,30,12,4,4,4,4])
for i,c in enumerate(C["countries"],2):
    body(ws,i,[c["rank"],c["name"],c["verdict"],c["num"],c["numlab"],c["why"],c["src"],c["date"],c["r"],c["k"],c["d"],c["x"]])
    col={"enter":OK,"watch":WARN}.get(c["verdict"])
    if col: ws.cell(row=i,column=3).font=Font(size=10,bold=True,color=col)
ws.freeze_panes="A2"

# Top five
ws=sheet("Top five")
ws.column_dimensions["A"].width=22; ws.column_dimensions["B"].width=112
r=1
for t in T["top"]:
    ws.cell(row=r,column=1,value=f'{t["rank"]}. {t["name"]}').font=Font(bold=True,size=13,color=INK)
    ws.cell(row=r,column=2,value=t["verdict"].upper()).font=Font(bold=True,size=9,color=OK if t["verdict"]=="enter" else WARN)
    r+=1
    for k,v in [("Product",t["product"]),("Scarce asset and cost",t["scarce"]),("Who holds it, who decides",t["who"]),
                ("Offtake",t["offtake"]),("Entry cost before capex",t["entrycost"]),("Cash to hold 50 MW",t["cash"]),("Timeline",t["timeline"]),("The one thing that kills it",t["killer"])]:
        ws.cell(row=r,column=1,value=k).font=Font(bold=True,size=9,color=MUTED)
        c=ws.cell(row=r,column=2,value=v); c.font=Font(size=10); c.alignment=Alignment(wrap_text=True,vertical="top")
        ws.row_dimensions[r].height=32 if len(v)>90 else 16
        r+=1
    r+=1
ws.cell(row=r,column=1,value="Just missed").font=Font(bold=True,size=11,color=INK); r+=1
for n in T["near"]:
    ws.cell(row=r,column=1,value=n["name"]).font=Font(bold=True,size=10)
    c=ws.cell(row=r,column=2,value=n["why"]); c.font=Font(size=10); c.alignment=Alignment(wrap_text=True,vertical="top")
    ws.row_dimensions[r].height=32; r+=1

# Greece facts
ws=sheet("Greece")
head(ws,1,["Figure","Value","Unit","Period","Publisher","URL","Checked"],[52,18,20,14,34,60,12])
i=2
for x in F["facts"]:
    if x["code"]!="GR": continue
    body(ws,i,[x["metric"],x["value"],x["unit"],x["period"],x["publisher"],x["url"],x["checked"]]); i+=1

# Tests
ws=sheet("Tests")
head(ws,1,["Test","Spain","Poland","Greece","Italy","Portugal","Read"],[22,40,40,44,40,40,50])
for i,t in enumerate(TE["tests"],2):
    body(ws,i,[t["test"],t["es"],t["pl"],t["gr"],t["it"],t["pt"],t["verdict"]])

# Routes
ws=sheet("Routes")
head(ws,1,["Market","Route","What it pays","Who can take it","Status","Read"],[8,30,50,40,40,40])
for i,x in enumerate(R["routes"],2):
    body(ws,i,[x["code"],x["route"],x["pays"],x["who"],x["status"],x["read"]])

# Cautions
ws=sheet("Cautions")
head(ws,1,["Market","Risk","Effect","Evidence"],[8,42,60,60])
for i,x in enumerate(B["breakers"],2):
    body(ws,i,[x["code"],x["risk"],x["effect"],x["evidence"]])

# News
ws=sheet("News")
head(ws,1,["Date","Market","What happened","Why it changes the read"],[12,8,70,70])
for i,x in enumerate(N["news"],2):
    body(ws,i,[x["date"],x["code"],x["head"],x["why"]])

# Sources
ws=sheet("Sources")
head(ws,1,["Market","Figure","Value","Publisher","URL","Checked"],[8,56,20,36,62,12])
for i,x in enumerate(F["facts"],2):
    body(ws,i,[x["code"],x["metric"],x["value"],x["publisher"],x["url"],x["checked"]])

wb.save(os.path.join(HERE,"europe-entry-screen.xlsx"))
print("saved")
