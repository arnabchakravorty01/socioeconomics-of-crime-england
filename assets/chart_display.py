"""Notebook and offline browser display. The notebook contains the Matplotlib chart calls."""
import html
import json
import math
from pathlib import Path
import numpy as np
import pandas as pd


def layer():
    return {"faces": [], "facecolors": [], "paths": [], "opacity": 1.0}


def path3(vertices, colour, width=1.2):
    return {"v": np.asarray(vertices, dtype=float).tolist(), "colour": colour, "width": width}


def bar_faces(x, y, z, colour, width=.62, depth=.60):
    from matplotlib.colors import to_rgb, to_hex
    a, b = x-width/2, x+width/2
    c, d = y-depth/2, y+depth/2
    v = [[a,c,0],[b,c,0],[b,d,0],[a,d,0],[a,c,z],[b,c,z],[b,d,z],[a,d,z]]
    sides = [[0,3,2,1],[4,5,6,7],[0,1,5,4],[3,7,6,2],[0,4,7,3],[1,2,6,5]]
    brightness = [.69, 1, .86, .74, .79, .91]
    colours = [to_hex(np.asarray(to_rgb(colour))*b) for b in brightness]
    return [[v[i] for i in side] for side in sides], colours


def figure_spec(scene):
    marks = scene["layer"]
    traces = []
    if marks["faces"]:
        x, y, z, ii, jj, kk, colors = [], [], [], [], [], [], []
        for face, col in zip(marks["faces"], marks["facecolors"]):
            start = len(x)
            for xx, yy, zz in face:
                x.append(xx); y.append(yy); z.append(zz)
            for i in range(1, len(face)-1):
                ii.append(start); jj.append(start+i); kk.append(start+i+1); colors.append(col)
        traces.append(dict(type="mesh3d", x=x,y=y,z=z,i=ii,j=jj,k=kk,facecolor=colors,
                           flatshading=True,lighting=dict(ambient=1,diffuse=0,specular=0,fresnel=0,roughness=1),
                           opacity=marks["opacity"], showscale=False, showlegend=False, hoverinfo="skip"))
    styles = {}
    for edge in marks["paths"]:
        key = (edge["colour"],edge["width"])
        xyz = styles.setdefault(key,[[],[],[]])
        for j in range(3):
            xyz[j].extend([v[j] for v in edge["v"]] + [None])
    for (colour,width),(x,y,z) in styles.items():
        traces.append(dict(type="scatter3d",mode="lines",x=x,y=y,z=z,line=dict(color=colour,width=width*2),
                           showlegend=False,hoverinfo="skip",connectgaps=False))
    for g in scene["groups"]:
        pts = g["points"]
        if not pts:
            continue
        x,y,z=zip(*(p["xyz"] for p in pts))
        # Dense surfaces expose cell centres to picking. Mesh shading supplies their visible colour.
        surface = scene["kind"] == "surface"
        traces.append(dict(type="scatter3d",name=g["name"],mode="lines+markers" if g["line"] else "markers",
                           x=list(x),y=list(y),z=list(z),marker=dict(size=2 if surface else g["size"],
                           color=g["colour"],opacity=.15 if surface else .85),line=dict(color=g["colour"],width=3),
                           text=[p["name"] for p in pts],customdata=[p["detail"] for p in pts],
                           hovertemplate="%{text}<br>%{customdata}<extra></extra>"))
    az,el=map(math.radians,[scene["az"],scene["el"]])
    eye=dict(x=1.9*math.cos(el)*math.cos(az),y=1.9*math.cos(el)*math.sin(az),z=1.9*math.sin(el))
    coord=dict(dragmode="orbit",camera=dict(eye=eye),aspectmode="manual",aspectratio=dict(x=1.55,y=1.35,z=1.03))
    for dim,axis in zip("xyz",scene["axes"]):
        coord[dim+"axis"]=dict(title=dict(text=axis["short"]),range=axis["range"],tickmode="array",
                               tickvals=axis["ticks"],ticktext=axis["labels"])
    return dict(data=traces,layout=dict(scene=coord,height=465,autosize=True,margin=dict(l=10,r=15,t=18,b=10),
                    legend=dict(orientation="h")),config=dict(responsive=True,displaylogo=False))


def as_records(df):
    # JSON null preserves unpublished and unsupported observations.
    return json.loads(df.to_json(orient="split",index=False,double_precision=15,force_ascii=False))


def make_page(template, scenes, tables=None, embedded=False):
    public_tables = {}
    if tables is not None and not embedded:
        public_tables={k:dict(title=v["title"],description=v["description"],**as_records(v["frame"])) for k,v in tables.items()}
    def safe_json(v):
        return json.dumps(v,ensure_ascii=False,allow_nan=False,separators=(",",":")).replace("<",r"\u003c")
    page=template
    if embedded:
        start,marker,tail=page.partition("<!--schema:start-->")
        if marker:page=start+tail.partition("<!--schema:end-->")[2]
    return (page.replace("__MODE__", "embedded" if embedded else "standalone")
            .replace("__FIGURE_DATA__",safe_json(list(scenes))).replace("__TABLE_DATA__",safe_json(public_tables)))


def interactive_bundle(template, scene):
    src=html.escape(make_page(template,[scene],embedded=True),quote=True)
    title=html.escape(scene["title"],quote=True)
    body=(f'<details><summary style="cursor:pointer">Rotate and inspect this figure</summary>'
          f'<iframe title="{title}" srcdoc="{src}" width="100%" height="710" '
          'style="border:0;width:100%;background:white"></iframe></details>')
    return {"application/vnd.plotly.v1+json":figure_spec(scene),"text/html":body,
            "text/plain":"Interactive 3D figure; the accompanying Matplotlib image is saved in this cell."}
