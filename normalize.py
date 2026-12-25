import argparse,json,re
from pathlib import Path
def normalize(text):
    # Conservative display formatting: preserve lexical words; no semantic rewriting.
    out=re.sub(r"\s+"," ",text).strip()
    if out: out=out[0].upper()+out[1:]
    if out and out[-1] not in ".!?": out += "."
    flags=[]
    if re.search(r"\b\d{1,2}/\d{1,2}/\d{4}\b",out): flags.append("ambiguous_date_format_review")
    if re.search(r"\b(rupees|rs\.?|inr)\s*\d",out,re.I): flags.append("currency_style_requires_project_rule")
    if re.search(r"\b(uh|um|erm)\b",out,re.I): flags.append("disfluency_preserved_review_if_required")
    return {"normalized":out,"flags":flags,"note":"Conservative formatting only; verify against the project rubric."}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("input",type=Path); ap.add_argument("--output",type=Path,default=Path("report.json")); a=ap.parse_args()
    items=json.loads(a.input.read_text(encoding="utf-8"))
    report=[{"id":x["id"],"raw":x["raw"],**normalize(x["raw"])} for x in items]
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    print(f"Processed {len(report)} examples -> {a.output}")
if __name__=="__main__": main()
