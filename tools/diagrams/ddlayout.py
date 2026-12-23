#!/usr/bin/env python3
"""Lay out a diagram spec with ELK and draw it in the diagram-design style.

Input:  tools/diagrams/<name>.diagram.yml   (nodes, zones, edges; see any *.diagram.yml here)
Output: tools/diagrams/<name>.html          (self-contained HTML + inline SVG, no external requests)
Then:   render_html.py turns the HTML into docs/assets/images/<name>.png.

ELK (the Eclipse Layout Kernel, layered algorithm, through elkjs) places the nodes, routes every
edge orthogonally around the nodes, lays out nested zones, and reserves room for edge labels.
This script sizes the nodes from their text, then draws ELK's result with the diagram-design
grammar: rounded right-angle connectors, labels on paper masks, type tags inside the box,
1-2 accent nodes, and the playbook palette. Status colors carry one meaning each:
  allowed (green)  admin or explicitly allowed access
  finding (red)    an open finding
  accent (amber)   the one focal path, if any
  normal (slate)   everything else

Needs: Node.js with elkjs (`npm ci` in tools/diagrams) and PyYAML.
Usage: python3 ddlayout.py [spec.diagram.yml ...]   (default: every *.diagram.yml here)

Spec keys
  slug, title, subtitle, desc        text; desc is the accessible description
  direction                          DOWN (default) or RIGHT
  spacing                            {node: 36, layer: 36, edge: 10}  (px; optional)
  zones: [{id, label, nodes: [...], parent: zone-id}]
  nodes: [{id, name, sub, tag, kind, width, layer: first|last}]
         kind: node | focal | store | external | finding | allowed | decision | terminal
  side_ports                         auto (default): an edge end moves to a side port when the
                                     other node is beside it; off: top and bottom only
  edges: [{from, to, label (text or a list of lines), status, dashed, dir: forward|back|both, end: arrow|tee,
           feedback: true (a loop-back edge: drawn, but does not set the top-to-bottom order),
           from_port/to_port: N|S|E|W (fixes the side; on a decision node, the vertex)}]
  rows: [[a, b, ...], ...]           nodes drawn side by side in one layer (DOWN only, one zone);
                                     neighbours connect side to side with a straight line
  labels                             inline (default: centred on the line on a small mask),
                                     or center / head / tail (beside the line, room reserved by ELK;
                                     an edge can override these with label_at)
  layout_edges: [[a, b], ...]        invisible edges that only steer placement
"""
import html
import json
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent

PAPER, PAPER2, INK, MUTED, SOFT = "#F7F9FB", "#EEF2F5", "#16263A", "#4F6478", "#52677D"
ACCENT, TINT = "#A85F00", "rgba(168,95,0,0.08)"
STATUS = {"normal": MUTED, "accent": ACCENT, "finding": "#A3473F", "allowed": "#2F7A4D", "link": "#1F5A8A"}
SANS = "'IBM Plex Sans', system-ui, sans-serif"
MONO = "'IBM Plex Mono', ui-monospace, monospace"
NAME_PX, SUB_PX, TAG_PX, LABEL_PX, ZONE_PX = 15, 11, 9, 10, 10
NAME_W, SUB_W, TAG_W, LABEL_W, ZONE_W = 8.7, 6.8, 6.6, 6.9, 7.6   # glyph widths incl. letter-spacing
PROBLEMS = []           # label collisions found by draw(); main() fails on any
HEADER = 92
ZONE_A = 0.025          # zone tint: ink at this opacity
MARGIN = 28


def esc(s):
    return html.escape(str(s), quote=True)


def lines(v):
    if v is None:
        return []
    return [v] if isinstance(v, str) else list(v)


def node_size(n):
    names, subs, tag = lines(n.get("name")), lines(n.get("sub")), n.get("tag")
    w = max([len(s) * NAME_W for s in names] + [len(s) * SUB_W for s in subs] + [len(tag or "") * TAG_W]) + 40
    w = max(n.get("width", 0), w, 140)
    h = len(names) * 19 + len(subs) * 15 + (16 if tag else 0) + 26
    if n.get("kind") == "decision":
        w, h = w * 1.5, h * 1.7
    return int(round(w / 4) * 4), int(round(h / 4) * 4)


def label_size(text, px=LABEL_PX, cw=LABEL_W):
    rows = text.split("\n")
    return round(max(len(r) for r in rows) * cw + 14), px + 8 + 13 * (len(rows) - 1)


SIDE = {"N": "NORTH", "S": "SOUTH", "E": "EAST", "W": "WEST"}


def row_info(spec, sizes):
    """Rows: nodes drawn side by side in one layer. ELK sees each row as one node; the
    edges between neighbours in a row are short straight side-to-side connectors drawn
    here, and every other edge meets the member through a port on the row's top or bottom.
    Returns {member: (row_id, x_offset, width)}, {row_id: (width, height)}, {edge index}."""
    members, rows, inner = {}, {}, set()
    edges = spec.get("edges", [])
    for r, ids in enumerate(spec.get("rows", [])):
        rid = f"row:{r}"
        h = max(sizes[i][1] for i in ids)
        x = 0
        for k, nid in enumerate(ids):
            members[nid] = (rid, x, sizes[nid][0])
            x += sizes[nid][0]
            if k + 1 < len(ids):
                gap = 48
                for i, e in enumerate(edges):
                    if {e["from"], e["to"]} == {nid, ids[k + 1]}:
                        inner.add(i)
                        if e.get("label"):
                            gap = max(gap, label_size(e["label"].upper())[0] + 28)
                x += gap
        rows[rid] = (x, h)
        for i, e in enumerate(edges):
            if e["from"] in ids and e["to"] in ids and i not in inner:
                raise SystemExit(f'{spec["slug"]}: edge {e["from"]} -> {e["to"]} joins row members that are not neighbours')
    return members, rows, inner


def build_graph(spec, sizes, sides=None, order=None):
    """order: {node id: (x, y) centre} from an earlier pass, to sort row ports."""
    sides, order = sides or {}, order or {}
    members, rows, inner = row_info(spec, sizes)
    sp = {"node": 36, "layer": 36, "edge": 10, **spec.get("spacing", {})}
    root = {
        "id": "root",
        "layoutOptions": {
            "elk.algorithm": "layered",
            "elk.direction": spec.get("direction", "DOWN"),
            "elk.edgeRouting": "ORTHOGONAL",
            "elk.hierarchyHandling": "INCLUDE_CHILDREN",
            "elk.json.shapeCoords": "ROOT",
            "elk.json.edgeCoords": "ROOT",
            "elk.spacing.nodeNode": str(sp["node"]),
            "elk.layered.spacing.nodeNodeBetweenLayers": str(sp["layer"]),
            "elk.spacing.edgeNode": "12",
            "elk.spacing.edgeEdge": str(sp["edge"]),
            "elk.layered.spacing.edgeNodeBetweenLayers": "12",
            "elk.layered.spacing.edgeEdgeBetweenLayers": str(sp["edge"]),
            "elk.spacing.edgeLabel": "6",
            "elk.spacing.labelNode": "8",
            "elk.edgeLabels.inline": "false",
            "elk.layered.edgeLabels.sideSelection": "SMART_DOWN",
            "elk.layered.nodePlacement.strategy": "NETWORK_SIMPLEX",
            "elk.layered.crossingMinimization.strategy": "LAYER_SWEEP",
            "elk.layered.considerModelOrder.strategy": "NODES_AND_EDGES",
            "elk.padding": "[top=0,left=0,bottom=0,right=0]",
            **{k: str(v) for k, v in spec.get("elk", {}).items()},
        },
        "children": [],
        "edges": [],
    }
    if members and spec.get("direction", "DOWN") not in ("DOWN", "UP"):
        raise SystemExit(f'{spec["slug"]}: rows need direction DOWN')
    zones = {z["id"]: z for z in spec.get("zones", [])}
    elk_nodes = {}
    for n in spec["nodes"]:
        if n["id"] in members:
            continue
        w, h = sizes[n["id"]]
        en = {"id": n["id"], "width": w, "height": h, "layoutOptions": {}}
        if n.get("kind") == "decision":
            # four fixed ports at the diamond's points, so edges meet a vertex, not the bounding box
            en["layoutOptions"]["elk.portConstraints"] = "FIXED_POS"
            en["ports"] = [
                {"id": f'{n["id"]}.N', "x": w / 2, "y": 0, "width": 0, "height": 0, "layoutOptions": {"elk.port.side": "NORTH"}},
                {"id": f'{n["id"]}.S', "x": w / 2, "y": h, "width": 0, "height": 0, "layoutOptions": {"elk.port.side": "SOUTH"}},
                {"id": f'{n["id"]}.W', "x": 0, "y": h / 2, "width": 0, "height": 0, "layoutOptions": {"elk.port.side": "WEST"}},
                {"id": f'{n["id"]}.E', "x": w, "y": h / 2, "width": 0, "height": 0, "layoutOptions": {"elk.port.side": "EAST"}},
            ]
        if n.get("layer") == "first":
            en["layoutOptions"]["elk.layered.layering.layerConstraint"] = "FIRST"
        elif n.get("layer") == "last":
            en["layoutOptions"]["elk.layered.layering.layerConstraint"] = "LAST"
        elk_nodes[n["id"]] = en
    layer_of = {n["id"]: n.get("layer") for n in spec["nodes"]}
    for rid, (w, h) in rows.items():
        en = {"id": rid, "width": w, "height": h, "ports": [],
              "layoutOptions": {"elk.portConstraints": "FIXED_POS"}}
        lay = {layer_of[m] for m, v in members.items() if v[0] == rid} - {None}
        if lay:
            en["layoutOptions"]["elk.layered.layering.layerConstraint"] = lay.pop().upper()
        elk_nodes[rid] = en

    def holder(nid):
        return members[nid][0] if nid in members else nid

    elk_zones = {}
    for zid, z in zones.items():
        lw, lh = label_size(z["label"], ZONE_PX, ZONE_W)
        # The label is drawn by draw(); ELK only reserves its room. Giving ELK the label itself
        # (placement INSIDE) inflates the zone several times over.
        elk_zones[zid] = {
            "id": "zone:" + zid,
            "layoutOptions": {
                # label bands at top and bottom; draw() uses whichever no edge crosses
                "elk.padding": f"[top={lh + 20},left=18,bottom={lh + 16},right=18]",
                "elk.nodeSize.constraints": "[MINIMUM_SIZE]",
                # elkjs applies this pair transposed for vertical layouts (checked with 0.12.2)
                "elk.nodeSize.minimum": (f"(0, {lw + 36})" if spec.get("direction", "DOWN") in ("DOWN", "UP") else f"({lw + 36}, 0)"),
                **{k: str(v) for k, v in spec.get("elk_zone", {}).items()},
            },
            "children": [],
        }
    placed = set()
    for zid, z in zones.items():
        for nid in z.get("nodes", []):
            h_ = holder(nid)
            if h_ in placed:
                continue
            if h_ != nid and any(m not in z["nodes"] for m, v in members.items() if v[0] == h_):
                raise SystemExit(f'{spec["slug"]}: a row must sit in one zone ({nid})')
            elk_zones[zid]["children"].append(elk_nodes[h_])
            placed.add(h_)
    for zid, z in zones.items():
        parent = z.get("parent")
        (elk_zones[parent]["children"] if parent else root["children"]).append(elk_zones[zid])
    for nid, en in elk_nodes.items():
        if nid not in placed:
            root["children"].append(en)
    kinds = {n["id"]: n.get("kind") for n in spec["nodes"]}
    row_ports = {}   # (member, side) -> [(port id, other node id)]

    def end(i, nid, port, default, role, other):
        if kinds.get(nid) == "decision":
            return f"{nid}.{port or default}"
        if nid in members:
            side = port or ("S" if role == "src" else "N")
            pid = f"{nid}.{role}{i}"
            row_ports.setdefault((nid, side), []).append((pid, other))
            return pid
        side = port or sides.get((i, role))
        if not side:
            return nid
        # a port on a chosen side; ELK spaces several ports on one side apart
        en = elk_nodes[nid]
        en["layoutOptions"]["elk.portConstraints"] = "FIXED_SIDE"
        pid = f"{nid}.{role}{i}"
        en.setdefault("ports", []).append({"id": pid, "width": 0, "height": 0,
                                           "layoutOptions": {"elk.port.side": SIDE[side]}})
        return pid

    for i, e in enumerate(spec.get("edges", [])):
        if i in inner:
            continue
        a, b = e["from"], e["to"]
        pa, pb = e.get("from_port"), e.get("to_port")
        # a feedback edge goes to ELK reversed, so it does not set the layer order;
        # draw() turns it back so the arrow still points at e["to"]
        if e.get("feedback"):
            a, b, pa, pb = b, a, pb, pa
        src = end(i, a, pa, "S", "src", b)
        dst = end(i, b, pb, "N", "dst", a)
        ee = {"id": f"e{i}", "sources": [src], "targets": [dst]}
        if e.get("label") and (spec.get("labels", "inline") != "inline" or e.get("label_side")):
            lw, lh = label_size(e["label"].upper())
            where = e.get("label_at", spec.get("labels", "center")).upper()
            # head means next to the drawn arrow: swap when the drawing reverses ELK's edge
            if (bool(e.get("feedback")) != (e.get("dir") == "back")) and where in ("HEAD", "TAIL"):
                where = {"HEAD": "TAIL", "TAIL": "HEAD"}[where]
            ee["labels"] = [{"id": f"e{i}l", "text": e["label"].upper(), "width": lw, "height": lh,
                             "layoutOptions": {"elk.edgeLabels.placement": where}}]
        elif e.get("label"):
            # inline: draw() centres the label on the line; ELK only keeps the line long enough
            lw, lh = label_size(e["label"].upper())
            vert = spec.get("direction", "DOWN") in ("DOWN", "UP")
            ee["labels"] = [{"id": f"e{i}l", "text": "", "width": 2 if vert else lw + 16,
                             "height": lh + 16 if vert else 2,
                             "layoutOptions": {"elk.edgeLabels.placement": "CENTER"}}]
        root["edges"].append(ee)
    for (nid, side), plist in row_ports.items():
        rid, xo, w = members[nid]
        h = rows[rid][1]
        if side in ("N", "S"):
            plist.sort(key=lambda p: order.get(p[1], (0, 0))[0])
            for j, (pid, _) in enumerate(plist):
                elk_nodes[rid]["ports"].append({"id": pid, "x": xo + w * (j + 1) / (len(plist) + 1),
                                                "y": 0 if side == "N" else h, "width": 0, "height": 0,
                                                "layoutOptions": {"elk.port.side": SIDE[side]}})
        else:
            plist.sort(key=lambda p: order.get(p[1], (0, 0))[1])
            for j, (pid, _) in enumerate(plist):
                elk_nodes[rid]["ports"].append({"id": pid, "x": xo if side == "W" else xo + w,
                                                "y": h * (j + 1) / (len(plist) + 1), "width": 0, "height": 0,
                                                "layoutOptions": {"elk.port.side": SIDE[side]}})
    for j, (a, b) in enumerate(spec.get("layout_edges", [])):
        root["edges"].append({"id": f"inv{j}", "sources": [holder(a)], "targets": [holder(b)]})
    return root


def place(spec, sizes, res):
    """Absolute shapes, with each row member cut out of its row."""
    shapes = walk(res, {})
    members, rows, _ = row_info(spec, sizes)
    for nid, (rid, xo, w) in members.items():
        r = shapes[rid]
        shapes[nid] = {"x": r["x"] + xo, "y": r["y"], "width": w, "height": rows[rid][1]}
    return shapes


def run_elk(graph):
    r = subprocess.run(["node", str(HERE / "elk_layout.mjs")], input=json.dumps(graph),
                       capture_output=True, text=True, check=True, cwd=HERE)
    return json.loads(r.stdout)


def walk(node, acc):
    for c in node.get("children", []):
        acc[c["id"]] = c
        walk(c, acc)
    return acc


def rounded_path(pts, r=8):
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        r1 = min(r, (abs(x1 - x0) + abs(y1 - y0)) / 2, (abs(x2 - x1) + abs(y2 - y1)) / 2)

        def step(ax, ay, bx, by):
            if abs(ax - bx) < 0.5:
                return ax, ay + (r1 if by > ay else -r1)
            return ax + (r1 if bx > ax else -r1), ay
        px, py = step(x1, y1, x0, y0)
        qx, qy = step(x1, y1, x2, y2)
        d += f" L{px:.1f},{py:.1f} Q{x1:.1f},{y1:.1f} {qx:.1f},{qy:.1f}"
    return d + f" L{pts[-1][0]:.1f},{pts[-1][1]:.1f}"


def draw_node(n, x, y, w, h):
    out = []
    cx, cy = x + w / 2, y + h / 2
    kind = n.get("kind", "node")
    fill, stroke, sw, ncol, rx = "#FFFFFF", INK, 1.1, INK, 6
    if kind == "focal":
        fill, stroke, sw, ncol = TINT, ACCENT, 1.4, ACCENT
    elif kind == "store":
        fill, stroke = PAPER2, MUTED
    elif kind == "external":
        fill, stroke, rx = "rgba(22,38,58,0.03)", "rgba(22,38,58,0.35)", 22
    elif kind == "terminal":
        fill, stroke, rx = "rgba(22,38,58,0.03)", "rgba(22,38,58,0.45)", h / 2
    elif kind == "finding":
        fill, stroke = "rgba(163,71,63,0.06)", STATUS["finding"]
    elif kind == "allowed":
        fill, stroke = "rgba(47,122,77,0.06)", STATUS["allowed"]
    if kind == "decision":
        out.append(f'<polygon points="{cx:.1f},{y:.1f} {x + w:.1f},{cy:.1f} {cx:.1f},{y + h:.1f} {x:.1f},{cy:.1f}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.1"/>')
    else:
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    names, subs, tag = lines(n.get("name")), lines(n.get("sub")), n.get("tag")
    total = (16 if tag else 0) + len(names) * 19 + len(subs) * 15
    yy = cy - total / 2 + 13
    if tag:
        out.append(f'<text x="{cx:.1f}" y="{yy - 1:.1f}" font-family="{MONO}" fill="{SOFT}" font-size="{TAG_PX}" letter-spacing="0.14em" text-anchor="middle">{esc(tag)}</text>')
        yy += 16
    for s in names:
        out.append(f'<text x="{cx:.1f}" y="{yy + 1:.1f}" font-family="{SANS}" fill="{ncol}" font-size="{NAME_PX}" font-weight="600" text-anchor="middle">{esc(s)}</text>')
        yy += 19
    for s in subs:
        out.append(f'<text x="{cx:.1f}" y="{yy:.1f}" font-family="{MONO}" fill="{SOFT}" font-size="{SUB_PX}" text-anchor="middle">{esc(s)}</text>')
        yy += 15
    return out


def choose_sides(spec, sizes):
    """First pass with every edge on the layer sides; then move an edge end to a side
    port when the other node lies clearly beside it. Edges then leave sideways instead
    of dropping into the gap between layers first, which keeps the layout compact."""
    shapes = place(spec, sizes, run_elk(build_graph(spec, sizes)))
    centres = {k: (v["x"] + v["width"] / 2, v["y"] + v["height"] / 2) for k, v in shapes.items()}
    if spec.get("side_ports", "auto") != "auto":
        return {}, centres
    members = row_info(spec, sizes)[0]
    down = spec.get("direction", "DOWN") in ("DOWN", "UP")
    sides = {}
    for i, e in enumerate(spec.get("edges", [])):
        a, b = shapes[e["from"]], shapes[e["to"]]
        # u = across the layers, v = along a layer
        def span(s):
            return ((s["x"], s["x"] + s["width"]), (s["y"], s["y"] + s["height"])) if down else \
                   ((s["y"], s["y"] + s["height"]), (s["x"], s["x"] + s["width"]))
        (av0, av1), (au0, au1) = span(a)
        (bv0, bv1), (bu0, bu1) = span(b)
        lo, hi = ("W", "E") if down else ("N", "S")
        same_layer = au0 < bu1 and bu0 < au1
        beside = bv0 > av1 + 24 or bv1 < av0 - 24
        if not beside or i in row_info(spec, sizes)[2]:
            continue
        toward_b, toward_a = (hi, lo) if bv0 > av1 else (lo, hi)
        if not e.get("from_port") and spec_kind(spec, e["from"]) != "decision" and e["from"] not in members:
            sides[(i, "src")] = toward_b
        if same_layer and not e.get("to_port") and spec_kind(spec, e["to"]) != "decision" and e["to"] not in members:
            sides[(i, "dst")] = toward_a
    return sides, centres


def spec_kind(spec, nid):
    return next((n.get("kind") for n in spec["nodes"] if n["id"] == nid), None)


def straighten(spec, res, shapes):
    """ELK sometimes leaves a small jog (down, a few px across, down). Slide one end along its
    box edge so the connector runs straight, when the new point stays 10px inside the box,
    12px from every other attach point on that edge, and clear of the edge's own labels."""
    boxes = {n["id"]: shapes[n["id"]] for n in spec["nodes"] if n.get("kind") != "decision"}

    def attach(pt):
        for nid, b in boxes.items():
            if b["x"] - 0.5 <= pt[0] <= b["x"] + b["width"] + 0.5:
                if abs(pt[1] - b["y"]) < 1:
                    return nid, "top"
                if abs(pt[1] - b["y"] - b["height"]) < 1:
                    return nid, "bottom"
        return None

    edges = [e for e in res.get("edges", []) if e["id"].startswith("e")]
    points = {}   # (edge id, start|end) -> (node, side, x)
    for e in edges:
        sec = e["sections"][0]
        for which, key in (("start", "startPoint"), ("end", "endPoint")):
            at = attach((sec[key]["x"], sec[key]["y"]))
            if at:
                points[(e["id"], which)] = (*at, sec[key]["x"])
    for e in edges:
        sec = e["sections"][0]
        for which in ("end", "start"):
            pts = [(sec["startPoint"]["x"], sec["startPoint"]["y"])] + \
                  [(q["x"], q["y"]) for q in sec.get("bendPoints", [])] + [(sec["endPoint"]["x"], sec["endPoint"]["y"])]
            if len(pts) < 4 or (e["id"], which) not in points:
                continue
            q = pts[::-1] if which == "end" else pts      # q[0] is the end being moved
            if not (abs(q[0][0] - q[1][0]) < 0.5 and abs(q[1][1] - q[2][1]) < 0.5 and abs(q[2][0] - q[3][0]) < 0.5):
                continue
            newx = q[3][0]
            if not 0.5 < abs(newx - q[0][0]) < 24:
                continue
            nid, side, _ = points[(e["id"], which)]
            bx = boxes[nid]
            if not bx["x"] + 10 <= newx <= bx["x"] + bx["width"] - 10:
                continue
            if any(k[0] != e["id"] and v[0] == nid and v[1] == side and abs(v[2] - newx) < 12 for k, v in points.items()):
                continue
            y0, y1 = sorted((q[0][1], q[3][1]))
            if any(l["x"] - 6 < newx < l["x"] + l["width"] + 6 and l["y"] < y1 and l["y"] + l["height"] > y0
                   for l in e.get("labels", [])):
                continue
            q = [(newx, q[0][1])] + q[3:]
            pts = q[::-1] if which == "end" else q
            sec["startPoint"] = {"x": pts[0][0], "y": pts[0][1]}
            sec["endPoint"] = {"x": pts[-1][0], "y": pts[-1][1]}
            sec["bendPoints"] = [{"x": x, "y": y} for x, y in pts[1:-1]]
            points[(e["id"], which)] = (nid, side, newx)


def hits_node(r, x0, y0, w, h, kind):
    """Does rect r = (x, y, w, h) overlap a node box, or the diamond inside it for a decision?"""
    x, y, rw, rh = r
    if not (x < x0 + w and x + rw > x0 and y < y0 + h and y + rh > y0):
        return False
    if kind != "decision":
        return True
    cx, cy = x0 + w / 2, y0 + h / 2
    def inside(px, py):
        return abs(px - cx) / (w / 2) + abs(py - cy) / (h / 2) <= 1
    pts = [(x + rw * i / 4, y + rh * j / 2) for i in range(5) for j in range(3)]
    verts = [(cx, y0), (x0 + w, cy), (cx, y0 + h), (x0, cy)]
    return any(inside(px, py) for px, py in pts) or any(x <= vx <= x + rw and y <= vy <= y + rh for vx, vy in verts)


def draw(spec):
    """Draw; an inline label that finds no free spot on its line moves beside the line
    (ELK then reserves its room) in a second pass."""
    # a label may be a list of lines
    spec = {**spec, "edges": [{**e, "label": "\n".join(e["label"])} if isinstance(e.get("label"), list) else e
                              for e in spec.get("edges", [])]}
    side = set()
    for _ in range(4):
        html_, problems, failed = _draw(spec)
        if not failed:
            break
        side |= failed
        spec = {**spec, "edges": [{**e, "label_side": True} if i in side else e
                                  for i, e in enumerate(spec["edges"])]}
    PROBLEMS.extend(f'{spec["slug"]}: {m}' for m in problems)
    return html_


def _draw(spec):
    sizes = {n["id"]: node_size(n) for n in spec["nodes"]}
    sides, centres = choose_sides(spec, sizes)
    res = run_elk(build_graph(spec, sizes, sides, centres))
    shapes = place(spec, sizes, res)
    straighten(spec, res, shapes)
    inner = row_info(spec, sizes)[2]
    W, H = res["width"], res["height"]
    ox, oy = MARGIN, HEADER
    title_w = max(len(spec["title"]) * 13.6, len(spec.get("subtitle", "")) * 6.9)
    VW, VH = round(max(W, title_w) + 2 * MARGIN), round(H + HEADER + MARGIN)
    ox += (VW - 2 * MARGIN - W) / 2 if title_w > W else 0
    nodes = {n["id"]: n for n in spec["nodes"]}

    zone_svg, zlabel_svg, edge_svg, label_svg, node_svg = [], [], [], [], []
    problems = []
    failed = set()
    segments = []
    seg_owner = []

    pair_edges = {}
    for i in sorted(inner):
        e = spec["edges"][i]
        pair_edges.setdefault(frozenset((e["from"], e["to"])), []).append(i)

    def inner_slot(i):
        e = spec["edges"][i]
        same = pair_edges[frozenset((e["from"], e["to"]))]
        return same.index(i), len(same)

    def inner_pts(e, i):
        a, b = shapes[e["from"]], shapes[e["to"]]
        j, k = inner_slot(i)
        y = oy + a["y"] + a["height"] * (j + 1) / (k + 1)
        if a["x"] < b["x"]:
            return [(ox + a["x"] + a["width"], y), (ox + b["x"], y)]
        return [(ox + a["x"], y), (ox + b["x"] + b["width"], y)]

    for i, e in enumerate(spec.get("edges", [])):
        if i in inner:
            p = inner_pts(e, i)
            segments.append((p[0], p[1]))
            seg_owner.append(i)
            continue
        sec = {x["id"]: x for x in res.get("edges", [])}[f"e{i}"]["sections"][0]
        p = [(sec["startPoint"]["x"], sec["startPoint"]["y"])] + [(b["x"], b["y"]) for b in sec.get("bendPoints", [])] + [(sec["endPoint"]["x"], sec["endPoint"]["y"])]
        segments += [((ox + a[0], oy + a[1]), (ox + b[0], oy + b[1])) for a, b in zip(p, p[1:])]
        seg_owner += [i] * (len(p) - 1)

    zone_boxes = [(ox + shapes["zone:" + z["id"]]["x"], oy + shapes["zone:" + z["id"]]["y"],
                   shapes["zone:" + z["id"]]["width"], shapes["zone:" + z["id"]]["height"]) for z in spec.get("zones", [])]

    def under(x, y):
        """The solid colour behind (x, y): paper with one zone tint per enclosing zone, so a
        label mask does not show as a lighter patch inside a zone."""
        depth = sum(1 for zx, zy, zw, zh in zone_boxes if zx <= x <= zx + zw and zy <= y <= zy + zh)
        c = [int(PAPER[k:k + 2], 16) for k in (1, 3, 5)]
        for _ in range(depth):
            c = [v * (1 - ZONE_A) + i * ZONE_A for v, i in zip(c, (0x16, 0x26, 0x3A))]
        return "#%02X%02X%02X" % tuple(round(v) for v in c)

    def crosses(r):
        for (x0, y0), (x1, y1) in segments:
            if min(x0, x1) <= r[2] and max(x0, x1) >= r[0] and min(y0, y1) <= r[3] and max(y0, y1) >= r[1]:
                return True
        return False

    placed = []   # label rects already drawn, zone labels included
    for z in spec.get("zones", []):
        s = shapes["zone:" + z["id"]]
        X, Y, ZW = ox + s["x"], oy + s["y"], s["width"]
        zone_svg.append(f'<rect x="{X:.1f}" y="{Y:.1f}" width="{ZW:.1f}" height="{s["height"]:.1f}" rx="8" fill="rgba(22,38,58,{ZONE_A})" stroke="rgba(22,38,58,0.30)" stroke-width="1" stroke-dasharray="6,4"/>')
        lw = len(z["label"]) * ZONE_W + 4
        xs = [X + 14] + [X + 14 + k * 24 for k in range(1, int((ZW - lw - 28) / 24) + 1)] + [X + ZW - 14 - lw]
        ZH = s["height"]
        bands = [Y + 23, Y + ZH - 12]                     # baselines: top band, bottom band
        spot = next(((x, b) for b in bands for x in xs if not crosses((x - 4, b - 13, x + lw + 4, b + 4))), None)
        if spot is None:
            spot = (X + 14, Y + 23)
            zlabel_svg.append(f'<rect x="{spot[0] - 4:.1f}" y="{spot[1] - 12:.1f}" width="{lw + 8:.1f}" height="16" rx="2" fill="{under(spot[0] + lw / 2, spot[1] - 4)}"/>')
        placed.append((spot[0] - 4, spot[1] - 13, lw + 8, 17))
        zlabel_svg.append(f'<text x="{spot[0]:.1f}" y="{spot[1]:.1f}" font-family="{MONO}" fill="{SOFT}" font-size="{ZONE_PX}" letter-spacing="0.14em">{esc(z["label"])}</text>')


    def place_inline(pts, txt, i, both=False):
        """Centre the label on its own line, on the longest free stretch, at least 12px from
        either end so it clears the arrowhead. Returns (x, y, w, h) in SVG coordinates."""
        lw, lh = label_size(txt)
        n = len(pts) - 1
        segs = sorted(((k, a, b) for k, (a, b) in enumerate(zip(pts, pts[1:]))),
                      key=lambda s: -(abs(s[2][0] - s[1][0]) + abs(s[2][1] - s[1][1])))
        cands = []
        for k, (x0, y0), (x1, y1) in segs:
            vertical = abs(x0 - x1) < 0.5
            L = abs(y1 - y0) if vertical else abs(x1 - x0)
            half = (lh if vertical else lw) / 2
            # 12px clear of an arrowhead, 4px clear of a plain end or a bend
            need0 = half + (12 if (k == 0 and both) else 4)
            need1 = half + (12 if k == n - 1 else 4)
            for f in [x / 20 for x in (10, 9, 11, 8, 12, 7, 13, 6, 14, 5, 15, 4, 16, 3, 17, 2, 18)]:
                d = L * f
                if d < need0 or L - d < need1:
                    continue
                cx, cy = (x0, y0 + (y1 - y0) * f) if vertical else (x0 + (x1 - x0) * f, y0)
                cands.append((cx - lw / 2, cy - lh / 2, lw, lh))
        def free(r):
            x, y, w, h = r
            for (sx0, sy0), (sx1, sy1) in (s for s, o in zip(segments, seg_owner) if o != i):
                if min(sx0, sx1) <= x + w and max(sx0, sx1) >= x and min(sy0, sy1) <= y + h and max(sy0, sy1) >= y:
                    return False
            for nid2, s2 in shapes.items():
                if nid2 in nodes and hits_node(r, ox + s2["x"], oy + s2["y"], s2["width"], s2["height"], nodes[nid2].get("kind")):
                    return False
            for zx, zy, zw, zh in zone_boxes:   # keep off zone borders
                for (ax, ay), (bx_, by_) in (((zx, zy), (zx + zw, zy)), ((zx, zy + zh), (zx + zw, zy + zh)),
                                             ((zx, zy), (zx, zy + zh)), ((zx + zw, zy), (zx + zw, zy + zh))):
                    if min(ax, bx_) <= x + w + 6 and max(ax, bx_) >= x - 6 and min(ay, by_) <= y + h + 6 and max(ay, by_) >= y - 6:
                        return False
            return all(x + w + 4 < px or px + pw + 4 < x or y + h + 2 < py or py + ph + 2 < y for px, py, pw, ph in placed)
        r = next((c for c in cands if free(c)), None)
        if r is None:
            _, (x0, y0), (x1, y1) = segs[0]
            r = ((x0 + x1) / 2 - lw / 2, (y0 + y1) / 2 - lh / 2, lw, lh)
            problems.append(f'label "{txt}" found no free spot on its line')
            failed.add(i)
        placed.append(r)
        return r

    eids = {e["id"]: e for e in res.get("edges", [])}
    for i, e in enumerate(spec.get("edges", [])):
        if i in inner:
            pts = inner_pts(e, i)
            if e.get("dir") == "back":
                pts = pts[::-1]
            labs = []
            if e.get("label"):
                txt = e["label"].upper()
                lw, lh = label_size(txt)
                j, k = inner_slot(i)
                ly = pts[0][1] + 8 if (k > 1 and j == k - 1) else pts[0][1] - 8 - lh   # last of several: below
                labs = [{"x": (pts[0][0] + pts[1][0]) / 2 - lw / 2 - ox, "y": ly - oy,
                         "width": lw, "height": lh, "text": txt}]
            ee = {"labels": labs}
        else:
            ee = eids[f"e{i}"]
            sec = ee["sections"][0]
            pts = [(sec["startPoint"]["x"], sec["startPoint"]["y"])] + [(b["x"], b["y"]) for b in sec.get("bendPoints", [])] + [(sec["endPoint"]["x"], sec["endPoint"]["y"])]
            pts = [(ox + x, oy + y) for x, y in pts]
            if (e.get("dir") == "back") != bool(e.get("feedback")):
                pts = pts[::-1]
        status = e.get("status", "normal")
        color = STATUS[status]
        dash = ' stroke-dasharray="5,4"' if e.get("dashed") else ""
        ends = f' marker-end="url(#m-{status}{"-tee" if e.get("end") == "tee" else ""})"'
        if e.get("dir") == "both":
            ends += f' marker-start="url(#m-{status}-start)"'
        edge_svg.append(f'<path d="{rounded_path(pts)}" fill="none" stroke="{color}" stroke-width="1.3"{dash}{ends}/>')
        if e.get("label") and spec.get("labels", "inline") == "inline" and not e.get("label_side"):
            x, y, w, h = place_inline(pts, e["label"].upper(), i, e.get("dir") == "both")
            ee = {"labels": [{"x": x - ox, "y": y - oy, "width": w, "height": h, "text": e["label"].upper(), "inline": True}]}
        for lab in ee.get("labels", []):
            lx, ly, lw, lh = ox + lab["x"], oy + lab["y"], lab["width"], lab["height"]
            for (sx0, sy0), (sx1, sy1) in (s for s, o in zip(segments, seg_owner) if o != i):
                if min(sx0, sx1) <= lx + lw and max(sx0, sx1) >= lx and min(sy0, sy1) <= ly + lh and max(sy0, sy1) >= ly:
                    problems.append(f'label "{lab["text"]}" covers another edge')
                    break
            if not lab.get("inline"):
                placed.append((lx, ly, lw, lh))
            for nid2, s2 in shapes.items():
                if nid2 in nodes and hits_node((lx, ly, lw, lh), ox + s2["x"], oy + s2["y"], s2["width"], s2["height"], nodes[nid2].get("kind")):
                    problems.append(f'label "{lab["text"]}" overlaps node {nid2}')
            lc = color if status in ("finding", "accent", "allowed") else SOFT
            label_svg.append(f'<rect x="{lx:.1f}" y="{ly:.1f}" width="{lw:.1f}" height="{lh:.1f}" rx="2" fill="{under(lx + lw / 2, ly + lh / 2)}"/>')
            for k, row in enumerate(lab["text"].split("\n")):
                label_svg.append(f'<text x="{lx + lw / 2:.1f}" y="{ly + 13 + 13 * k:.1f}" font-family="{MONO}" fill="{lc}" font-size="{LABEL_PX}" letter-spacing="0.08em" text-anchor="middle">{esc(row)}</text>')

    for nid, n in nodes.items():
        s = shapes[nid]
        node_svg += draw_node(n, ox + s["x"], oy + s["y"], s["width"], s["height"])

    markers = []
    for k, c in STATUS.items():
        markers.append(f'<marker id="m-{k}" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{c}"/></marker>')
        markers.append(f'<marker id="m-{k}-start" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto-start-reverse"><polygon points="0 0, 8 3, 0 6" fill="{c}"/></marker>')
        markers.append(f'<marker id="m-{k}-tee" markerWidth="4" markerHeight="14" refX="3" refY="7" orient="auto"><rect x="1" y="0" width="2.4" height="14" fill="{c}"/></marker>')

    head = [f'<rect width="{VW}" height="{VH}" fill="{PAPER}"/>',
            f'<text x="{MARGIN}" y="42" font-family="{SANS}" fill="{INK}" font-size="22" font-weight="600">{esc(spec["title"])}</text>']
    if spec.get("subtitle"):
        head.append(f'<text x="{MARGIN}" y="64" font-family="{MONO}" fill="{SOFT}" font-size="11">{esc(spec["subtitle"])}</text>')
    body = "\n      ".join(head + zone_svg + edge_svg + zlabel_svg + label_svg + node_svg)
    slug = spec["slug"]
    return (f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{esc(spec["title"])}</title>
  <!-- Generated by tools/diagrams/ddlayout.py from {slug}.diagram.yml. Edit the spec, not this file. -->
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ background: {PAPER}; color: {INK}; font-family: {SANS}; padding: 2rem; }}
    .diagram-container {{ width: 100%; overflow-x: auto; }}
    svg {{ display: block; width: 100%; min-width: {VW}px; }}
  </style>
</head>
<body>
  <div class="diagram-container">
    <svg viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{slug}-title {slug}-desc">
      <title id="{slug}-title">{esc(spec["title"])}</title>
      <desc id="{slug}-desc">{esc(spec["desc"])}</desc>
      <defs>{"".join(markers)}</defs>
      {body}
    </svg>
  </div>
</body>
</html>
""", problems, failed)


NODE_KEYS = {"id", "name", "sub", "tag", "kind", "width", "layer"}
EDGE_KEYS = {"from", "to", "label", "status", "dashed", "dir", "end", "feedback",
             "from_port", "to_port", "label_at"}


def check_keys(spec, path):
    """Reject unknown node and edge keys. An unquoted comma in a flow mapping
    ({name: Identity, DNS, sub: ...}) silently cuts the value short and leaves a stray key."""
    bad = [f'node {n.get("id")}: {sorted(set(n) - NODE_KEYS)}' for n in spec.get("nodes", []) if set(n) - NODE_KEYS]
    bad += [f'edge {e.get("from")}->{e.get("to")}: {sorted(set(e) - EDGE_KEYS)}'
            for e in spec.get("edges", []) if set(e) - EDGE_KEYS]
    bad += [f'edge {e.get("from")}->{e.get("to")}: label {e["label"]!r} is not text (quote yes, no, on, off)'
            for e in spec.get("edges", []) if "label" in e and not isinstance(e["label"], (str, list))]
    ids = {n.get("id") for n in spec.get("nodes", [])}
    bad += [f'edge {e.get("from")!r}->{e.get("to")!r}: endpoint is not a node id (an unquoted id such as off reads as false)'
            for e in spec.get("edges", []) if e.get("from") not in ids or e.get("to") not in ids]
    bad += [f'node id {n.get("id")!r} is not text' for n in spec.get("nodes", []) if not isinstance(n.get("id"), str)]
    if bad:
        raise SystemExit(f"{path.name}: unknown keys or non-text labels (quote values that contain commas): "
                         + "; ".join(bad))


def main():
    specs = [Path(a).resolve() for a in sys.argv[1:]] or sorted(HERE.glob("*.diagram.yml"))
    for p in specs:
        spec = yaml.safe_load(p.read_text())
        check_keys(spec, p)
        out = p.with_name(p.name.replace(".diagram.yml", ".html"))
        out.write_text(draw(spec))
        print("wrote", out.name)
    for msg in PROBLEMS:
        print("ERROR", msg, file=sys.stderr)
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
