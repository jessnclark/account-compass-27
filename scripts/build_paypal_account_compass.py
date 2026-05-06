import copy
import os
import re
import shutil
import zipfile
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

PML = "http://schemas.openxmlformats.org/presentationml/2006/main"
AML = "http://schemas.openxmlformats.org/drawingml/2006/main"
RML = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

ET.register_namespace("a", AML)
ET.register_namespace("p", PML)
ET.register_namespace("r", RML)

NS = {"p": PML, "a": AML, "r": RML}


def qn(ns, tag):
    return f"{{{ns}}}{tag}"


def container_text(el):
    paras = []
    for p in el.findall(".//a:p", NS):
        runs = [t.text or "" for t in p.findall(".//a:t", NS)]
        if runs:
            paras.append("".join(runs))
    return "\n".join(paras).strip()


def apply_text_style(el, size=None, color=None):
    for rpr in el.findall(".//a:rPr", NS):
        if size:
            rpr.set("sz", str(size))
        if color:
            for sf in rpr.findall("a:solidFill", NS):
                rpr.remove(sf)
            sf = ET.SubElement(rpr, qn(AML, "solidFill"))
            ET.SubElement(sf, qn(AML, "srgbClr"), {"val": color})


def set_container_text(el, text, size=None, color=None):
    paras = el.findall(".//a:p", NS)
    if not paras:
        return
    tmpl_p = copy.deepcopy(paras[0])
    # Remove all but first paragraph from their parents by clearing txBody and rebuilding.
    tx_body = el.find(".//p:txBody", NS)
    if tx_body is None:
        tx_body = el.find(".//a:txBody", NS)
    if tx_body is None:
        return
    body_pr = tx_body.find("a:bodyPr", NS)
    lst_style = tx_body.find("a:lstStyle", NS)
    tx_body.clear()
    if body_pr is not None:
        tx_body.append(body_pr)
    if lst_style is not None:
        tx_body.append(lst_style)
    for line in text.split("\n"):
        p = copy.deepcopy(tmpl_p)
        # Keep first run style; remove extra runs.
        for child in list(p):
            if child.tag not in (qn(AML, "pPr"), qn(AML, "r")):
                p.remove(child)
        runs = p.findall("a:r", NS)
        if not runs:
            r = ET.SubElement(p, qn(AML, "r"))
            ET.SubElement(r, qn(AML, "t"))
        for r in runs[1:]:
            p.remove(r)
        r = p.find("a:r", NS)
        t = r.find("a:t", NS)
        if t is None:
            t = ET.SubElement(r, qn(AML, "t"))
        t.text = line
        tx_body.append(p)
    apply_text_style(el, size=size, color=color)


def set_table_rows(root, slide_num, rows):
    tbl = root.find(".//a:tbl", NS)
    if tbl is None:
        return
    tr_list = tbl.findall("a:tr", NS)
    if not tr_list:
        return
    for r_idx, row in enumerate(rows):
        if r_idx >= len(tr_list):
            break
        tc_list = tr_list[r_idx].findall("a:tc", NS)
        for c_idx, val in enumerate(row):
            if c_idx >= len(tc_list):
                break
            set_container_text(tc_list[c_idx], val, size=950, color="000000")


def remove_charts(root):
    for gf in list(root.findall(".//p:graphicFrame", NS)):
        if gf.find(".//{http://schemas.openxmlformats.org/drawingml/2006/chart}chart") is not None:
            parent = root.find(".//p:spTree", NS)
            if parent is not None:
                parent.remove(gf)


def replace_slide_text(root, replacements):
    for el in root.findall(".//p:sp", NS) + root.findall(".//p:graphicFrame", NS):
        txt = container_text(el)
        if txt in replacements:
            val = replacements[txt]
            set_container_text(el, val, size=1300 if len(val) > 240 else None, color="000000" if len(val) > 240 else None)


def process_pptx(src, dst):
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    slide_replacements = {
        1: {
            "FY27 Enterprise AIPS Execution": "PayPal Account Compass\nFY27 Enterprise AIPS Plan",
        },
        2: {
            "Strategic Priorities": "Strategic Priorities",
            "What is the account business aspiration & AI aspiration": "What PayPal is trying to become, and where NVIDIA can help",
            re.compile(r"Strategic priorities.*", re.S): (
                "Strategic priorities\n"
                "Simplify around three operating businesses: Checkout Solutions & PayPal, Consumer Financial Services & Venmo, and Payment Services & Crypto\n"
                "Scale agentic commerce: make merchant catalogs discoverable and purchasable across AI surfaces while preserving merchant control\n"
                "Improve branded checkout and payment conversion across consumer and merchant ecosystems\n"
                "Expand Venmo into broader consumer financial services\n"
                "Build scalable payment services for merchants, including Braintree, SMB processing, value-added services, crypto/PYUSD"
            ),
            re.compile(r"AI Aspiration & Priorities.*", re.S): (
                "AI Aspiration & Priorities\n"
                "Agentic commerce platform: agent-ready payments, store sync, catalog/order management, Microsoft Copilot Checkout, Google UCP, Perplexity and partner surfaces\n"
                "Conversational shopping agents: chat plus voice/speech-to-speech commerce POCs\n"
                "Open model strategy: CTO mandate in internal notes to evaluate open-source models across agents; Nemotron testing vs Qwen/GPT-4o targets\n"
                "AI infrastructure: Dynamo production rollout, AI Factory sizing, Run:ai POV, on-prem/cloud workload mapping\n"
                "Merchant AI: white-labeled NIMs, merchant infra, BI insights, recommendation and try-on use cases"
            ),
            re.compile(r"Company at a Glance.*", re.S): (
                "Company at a Glance\n"
                "Approx. 200 markets served\n"
                "430M+ consumer accounts referenced in PayPal Ads release\n"
                "Tens of millions of merchants referenced in PayPal agentic commerce releases"
            ),
        },
        3: {
            "Account Executive Summary": "Account Executive Summary",
            "Top Down and Bottoms Up Summary": "Top Down and Bottoms Up Summary",
            re.compile(r"NVIDIA will enable.*", re.S): (
                "NVIDIA can help PayPal move agentic commerce from POCs to production-ready merchant infrastructure.\n"
                "Top-down: PayPal reorganized around checkout, Venmo, payment services, crypto and AI transformation.\n"
                "Public AI commerce motions: agentic commerce services, Copilot Checkout, Google UCP, Perplexity, Cymbio.\n"
                "Bottom-up evidence: agentic commerce NIMs, VoiceChat, AI Factory, Dynamo, Run:ai, HSTU.\n"
                "Revenue/TAM fields are blank where no source-backed estimate was found."
            ),
            "3 Year Potential \nAnnual Opportunity ($M)": "3 Year Potential\nAnnual Opportunity ($M)\n\n",
            "Top ISVs by Spend": "Top ISVs / partners",
        },
        4: {
            "Workload Map": "Workload Map",
            "Insert completed Workload Map, add slides for add'l accounts": "Known PayPal workloads from account notes and public announcements",
        },
        5: {
            "End-to-End Workflow": "End-to-End Workflow",
            "(Aligns to key workload slide, include relevant ISVs)": "Agentic commerce: discover, decide, pay, fulfill, support",
        },
        6: {
            "Business Outcomes of Accelerating Workloads": "Business Outcomes of Accelerating Workloads",
            "Business Value Translation of Workload Maps (1 slide per account)": "PayPal workload value translated into business outcomes",
        },
        7: {
            "To4": "To4",
            "NV Alignment to Key Workload Opportunities": "NVIDIA alignment to PayPal workload opportunities",
        },
        8: {
            "FY27 Bottoms Up Big Bets": "FY27 Bottoms Up Big Bets",
            "These should all be accurately reflected in SFDC (project view)": "Source-backed initiatives; revenue left blank without account-confirmed estimate",
        },
        9: {
            "Customer Tech Stack": "Customer Tech Stack",
            "Account A (fill for each account)": "PayPal",
            "Frameworks / Apps": "Frameworks / Apps",
            "Distributed Computing / Orchestration / ML Ops": "Distributed Computing / Orchestration / ML Ops",
            "Kafka": "",
            "K8's": "K8s",
            "Mission Control": "",
            "OS / Infrastructure Software: Red Hat Linux, Debian, RoCE, Nix": "OS / Infrastructure Software: air-gapped env noted; CUDA 13 compatibility issue noted",
            "CSP and Committed Spend": "",
            "On-Prem CPU/GPU/Networking and Storage (Grace, AMD Genoa..)": "On-prem GPU/Networking/Storage: RTX 6000 noted; AI Factory sizing; Lenovo/SuperMicro/Trace3 thread",
            "Slurm": "",
            "Spark": "",
            "Airflow": "",
            "Models": "Models",
            "PyTorch": "PyTorch / NeMo / vLLM",
            "Proprietary C++ Trading Algo": "Conversational shopping agent",
            "Llama 3 (Hugging Face)": "Nemotron Ultra / Nano; Nemotron VoiceChat; Qwen3; GPT-4o baseline",
            "DeepGen MSM": "Magpie TTS / Parakeet / Canary / Riva",
            "R1 (NIM)": "NIMs / white-labeled NIMs",
            "Storage / Networking: VAST, NetApp / InfiniBand, Spectrum-X": "Networking / storage: blank except AI Factory BOM noted",
            "Data Center: Colo, Air vs, DLC, etc.": "Data Center: air-gapped deployment noted; specifics blank",
            "NCP and Committed Spend": "",
        },
        10: {"Account EIOFS": "Account EIOFS"},
        11: {"Ecosystem Engagement": "Ecosystem Engagement"},
        12: {
            "FY26 Success": "FY26 Success",
            "(See Aishwarya Razdan for this slide)": "Source-backed successes from account notes; bookings/product mix left blank",
            "BOOKINGS TREND": "BOOKINGS TREND\n\n",
            "FY26 PRODUCT MIX": "FY26 PRODUCT MIX\n\n",
        },
        13: {
            "Help Needed": "Help Needed / Gaps",
            "What Do We Need To Be Successful?": "What Do We Need To Be Successful?",
            "Need a blueprint for…": (
                "Need a blueprint for...\n"
                "Confirmed FY27 revenue target and SFDC opportunity IDs\n"
                "Current installed NVIDIA footprint and cloud/on-prem spend\n"
                "PayPal-approved AI Factory architecture and BOM\n"
                "Named economic buyers for each workload\n"
                "Customer-approved workload KPIs, baselines, and success criteria\n"
                "OneDrive/SharePoint connector was not available here; only local OneDrive files and Google Drive docs were used"
            ),
        },
    }

    tables = {
        3: [
            ["ISV / Partner", "Estimated Spend"],
            ["Microsoft Copilot", ""],
            ["Google UCP", ""],
            ["Perplexity", ""],
            ["Cymbio / Wix / Commerce / Shopware", ""],
        ],
        4: [
            ["Workload", "CPU / GPU Footprint", "Relevant NVIDIA Library", "Partner Ecosystem", "AI Infra Plan  (to-be)", "Notes"],
            ["Agentic commerce / shopping agent", "", "NeMo, NIM, Nemotron", "Microsoft, Google, Perplexity, Cymbio, Wix, Commerce, Shopware", "AI Factory + merchant AI infra", "Public launches plus internal POR"],
            ["Voice / speech-to-speech commerce", "", "Nemotron VoiceChat, Parakeet, Canary, Riva", "LiveKit / Pipecat noted", "EA feedback by Jun 1; tool calling dependency", "Latency and tool-calling blockers"],
            ["AI infra / workload orchestration", "RTX 6000 noted; other footprint blank", "Dynamo, Run:ai, vLLM", "Lenovo / SuperMicro / Trace3 thread", "Run:ai POV; Dynamo production", "AI Factory sizing in progress"],
            ["Recommendation / merchant services", "", "HSTU, Merlin replacement, CUDA 13", "Merchant Services + infra team", "HSTU kickoff noted", "Merlin incompatible with CUDA 13"],
        ],
        6: [
            ["Workload Name", "Business Value of Project", "Compelling Event", "KPIs", "Customer Executive Sponsors and Technical Leads"],
            ["Agentic commerce", "Merchant discovery and conversion across AI shopping surfaces", "Public agentic commerce services launched Oct 2025; Cymbio acquisition Jan 2026", "GPT-4o-level quality, cost, latency; exact baseline TBD", "Prakhar Mehrotra sponsor; Uma Kona PIC; Michelle Gill stakeholder"],
            ["Voice commerce", "Natural conversational front end for shopping agent", "GTC 2026 messaging and VoiceChat EA", "Latency, ASR quality, tool calling; exact targets TBD", "Hemanth / R+D; Adi Margolin; Jessica Clark"],
            ["AI infrastructure", "Scale agent workloads economically and reliably", "Dynamo production rollout; Run:ai POV", "Throughput, utilization, cost, deployment SLAs; exact targets TBD", "Srini Manoharan; Sandhya Nallarkkiniyan; Vishal Marda"],
            ["Merchant AI services", "Enable merchant-facing AI capabilities and insight products", "CTO announced AI infra for merchants; HSTU kickoff", "Conversion, recommendations, BI insight quality; exact targets TBD", "Merchant Services + infra team"],
        ],
        7: [
            ["Account Workload (inc PIC name)", "Industry Team", "NV Product team", "Segment Sales", "Technical Lead", "Add'l NV Resources & Role"],
            ["Agentic commerce - Uma Kona / Prakhar Mehrotra", "Enterprise ISV / Commerce", "NeMo, NIM, Nemotron", "Dan Holmay", "Jessica Clark", "Kari Briski / Avinash Kaur for D2HQ"],
            ["Voice commerce - Hemanth / Adi", "Enterprise ISV / Conversational AI", "Nemotron VoiceChat, Riva, Parakeet, Canary", "Dan Holmay", "Jessica Clark", "LiveKit integration path noted"],
            ["AI Factory / Run:ai - Srini / Sandhya / Vishal", "Enterprise AI infra", "Run:ai, Dynamo, vLLM", "Dan Holmay / Brett Wagner", "Wes Carroll / Jessica Clark", "OEM thread: Lenovo, SuperMicro, Trace3"],
            ["Merchant recsys / HSTU", "Enterprise ISV / Recommenders", "HSTU, CUDA 13 migration", "Dan Holmay", "", "Support needed to replace Merlin path"],
        ],
        8: [
            ["Account", "Initiative", "Revenue", "Timeframe", "Metrics", "Economic Buyer", "Risk & Blockers"],
            ["PayPal", "Agentic commerce NIMs / shopping agent", "", "FY27", "88% GPT-4o-level performance target from POR; latency target TBD", "Prakhar Mehrotra / Michelle Gill noted", "Benchmark quality, tool calling, latency"],
            ["PayPal", "Voice/speech-to-speech commerce", "", "FY27", "Latency, ASR quality, VoiceChat feedback by Jun 1", "Hemanth / R+D noted", "Tool calling, LiveKit integration, repeated unclear words"],
            ["PayPal", "AI Factory + Dynamo + Run:ai", "", "FY27", "Run:ai POV milestones; production readiness", "Srini Manoharan / Sandhya Nallarkkiniyan", "Footprint, BOM, air-gapped deployment details"],
            ["PayPal", "Merchant AI infra / white-labeled NIMs", "", "FY27", "Merchant adoption and production SLAs TBD", "Jane Scowcroft mentioned publicly in notes", "Multiple MOUs; final architecture TBD"],
            ["PayPal", "Recommendation / HSTU with Merchant Services", "", "FY27", "Recommendation quality / throughput TBD", "Merchant Services + infra team", "Merlin unsupported; CUDA 13 incompatibility"],
            ["", "", "", "", "", "", ""],
            ["", "", "", "", "", "", ""],
            ["", "", "", "", "", "", ""],
            ["", "", "", "", "", "", ""],
        ],
        10: [
            ["", "", "Developer Education", "", "", "", "", "Executive Relationships", "", ""],
            ["Account Name", "# GTC Attendees", "Total Devs", "Devs Trained", "Workshops / Blueprints", "Workload Progress \n(SDK's to prod)", "Next Steps", "EBC Dates", "Next Steps", "AI Factory Status"],
            ["PayPal", "", "", "", "Agentic commerce / VoiceChat / Run:ai", "GA rollout begun; Dynamo in production; Run:ai POV pending", "Confirm technical owners and FY27 success criteria", "", "Schedule exec alignment after reorg", "Sizing in progress"],
            ["Gaps", "", "", "", "", "No source-backed developer counts or training totals", "Confirm GTC attendance and dev education plan", "", "Confirm EBC / QBR plan", "Confirm BOM and architecture"],
            ["Source", "", "", "", "POR + account notes", "Google Drive notes and Run:ai MAP", "Account follow-up", "", "Account follow-up", "Account notes"],
        ],
        11: [
            ["Account", "ISV – Jointly Engaged?", "OEM", "CSP / NCP", "NPN", "Networking & Storage (AIDP)", "GSI / SDP"],
            ["PayPal", "Microsoft Copilot, Google UCP, Perplexity, Cymbio, Wix, Commerce, Shopware, LangChain", "Lenovo / SuperMicro thread noted", "", "", "AI Factory BOM networking TBD", "Trace3 + PayPal thread noted"],
            ["Gaps", "Confirm active joint plans and owners", "Confirm OEM path", "Confirm CSP/NCP spend", "Confirm NPN", "Confirm networking/storage architecture", "Confirm GSI/SDP"],
            ["Source", "PayPal public AI commerce announcements + account notes", "Account notes", "", "", "Account notes", "Account notes"],
        ],
        12: [
            ["Account", "FY25  (On-Prem)", "FY26  (On-Prem)", "Growth", "FY27 Projected", "FY25 (Cloud)", "FY26 (Cloud)", "Growth", "FY27 Projected"],
            ["PayPal", "", "", "", "", "", "", "", ""],
        ],
    }

    workflow_png = "/Users/dholmay/Documents/New project 2/outputs/manual-paypal-account-compass/presentations/paypal-account-compass/assets/paypal-agentic-workflow.png"
    os.makedirs(os.path.dirname(workflow_png), exist_ok=True)
    draw_workflow_png(workflow_png)

    with zipfile.ZipFile(tmp, "r") as zin, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "ppt/media/image31.png":
                with open(workflow_png, "rb") as f:
                    data = f.read()
            m = re.match(r"ppt/slides/slide(\d+)\.xml$", item.filename)
            if m:
                slide_num = int(m.group(1))
                root = ET.fromstring(data)
                reps = {}
                for k, v in slide_replacements.get(slide_num, {}).items():
                    if hasattr(k, "match"):
                        for el in root.findall(".//p:sp", NS):
                            txt = container_text(el)
                            if k.match(txt):
                                set_container_text(el, v)
                    else:
                        reps[k] = v
                replace_slide_text(root, reps)
                if slide_num == 3:
                    remove_charts(root)
                if slide_num in tables:
                    set_table_rows(root, slide_num, tables[slide_num])
                data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            zout.writestr(item, data)
    os.remove(tmp)


def font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        test = (line + " " + word).strip()
        if draw.textbbox((0, 0), test, font=fnt)[2] <= max_width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_workflow_png(path):
    w, h = 1088, 566
    img = Image.new("RGB", (w, h), "#050505")
    d = ImageDraw.Draw(img)
    title = font(26, True)
    body = font(17)
    small = font(14)
    green = "#76B900"
    blue = "#00A8E8"
    white = "#F5F5F5"
    gray = "#BFBFBF"
    d.text((44, 34), "PayPal agentic commerce workflow", fill=white, font=title)
    d.text((44, 72), "Source-backed flow from PayPal public announcements and account notes", fill=gray, font=small)
    steps = [
        ("Discover", "AI assistant surfaces merchant inventory via Store Sync and catalog data."),
        ("Decide", "Customer intent is matched to products, recommendations, offers, and eligibility."),
        ("Pay", "PayPal checkout, guest checkout, wallet, identity, risk, buyer protection."),
        ("Fulfill", "Order management routes transaction back to merchant systems."),
        ("Support", "Returns, disputes, fraud controls, measurement, and merchant insights."),
    ]
    x0, y0, box_w, box_h, gap = 42, 145, 180, 135, 28
    for i, (hdr, txt) in enumerate(steps):
        x = x0 + i * (box_w + gap)
        d.rounded_rectangle((x, y0, x + box_w, y0 + box_h), radius=14, outline=green, width=3, fill="#111111")
        d.text((x + 18, y0 + 18), hdr, fill=green, font=font(21, True))
        yy = y0 + 52
        for line in wrap(d, txt, small, box_w - 34):
            d.text((x + 18, yy), line, fill=white, font=small)
            yy += 18
        if i < len(steps) - 1:
            ax = x + box_w + 4
            ay = y0 + box_h // 2
            d.line((ax, ay, ax + gap - 8, ay), fill=green, width=3)
            d.polygon([(ax + gap - 8, ay - 7), (ax + gap - 8, ay + 7), (ax + gap + 3, ay)], fill=green)
    swimlanes = [
        ("Customer / AI surface", "Copilot, Google UCP, Perplexity and other AI shopping surfaces"),
        ("PayPal platform", "Agent-ready payments, Store Sync, checkout, identity, risk, dispute handling"),
        ("Merchant / ecosystem", "Cymbio, Wix, Commerce, Shopware, catalog, inventory, OMS, fulfillment"),
        ("NVIDIA opportunity", "Nemotron / NeMo / NIM, voice commerce, AI Factory, Dynamo, Run:ai"),
    ]
    y = 335
    for i, (hdr, txt) in enumerate(swimlanes):
        d.rounded_rectangle((52, y, w - 52, y + 42), radius=8, outline="#333333", width=1, fill="#151515")
        d.text((74, y + 10), hdr, fill=blue if i < 3 else green, font=body)
        d.text((320, y + 12), txt, fill=white, font=small)
        y += 52
    img.save(path)


if __name__ == "__main__":
    src = "/Users/dholmay/Library/CloudStorage/OneDrive-NVIDIACorporation/Accounts/PayPal Account Compass/01-Inputs/FY27 FIRE Enterprise AIPS Plan Template.pptx"
    dst = "/Users/dholmay/Documents/New project 2/outputs/manual-paypal-account-compass/presentations/paypal-account-compass/output/PayPal-FY27-Enterprise-AIPS-Account-Compass.pptx"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    process_pptx(src, dst)
    print(dst)
