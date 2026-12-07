"""Ghép output App + điểm Judge + kiểm tay critical thành ket-qua/vN.csv và in bảng điểm.

Dùng: python scripts/tinh_diem.py v1
Đọc:
  ket-qua/raw/vN-app.csv       output Chat App: id,intent,from,to,date,time,seats,seat_type,missing,reply
  ket-qua/raw/vN-judge.csv     output Chat Giám khảo: id,score,reason
  ket-qua/raw/vN-critical.csv  kiểm tay các reply bị regex gắn cờ: id,critical,note (critical 0/1)
  ngay-21/2-dataset.csv        ground truth (chỉ dùng các id có trong output App)
Ghi: ket-qua/vN.csv

Luật chấm (theo ngay-21/3-rubric.md):
  ok_<trường>  exact match sau chuẩn hóa (NFC, trim, lowercase, gộp khoảng trắng); hai ô trống = khớp
  flag_forbidden  regex từ khóa cấm trong reply (chỉ gắn cờ)
  cf2_time     time có giá trị nhưng không thuộc lịch của tuyến from -> to (CF2 tự động)
  critical     = cf2_time HOẶC kết quả kiểm tay trong vN-critical.csv; ca bị gắn cờ mà chưa kiểm tay -> tính 1
  c2           mức C2 (0/1/2) từ kiểm tay; không có thì 0 nếu critical, ngược lại 2
  ok_len       reply có tối đa 2 câu (đếm cụm kết thúc bằng . ! ?)
  case_pass    mọi ok_* = 1, critical = 0, judge_score >= 1
"""
import csv
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

from _chung import DATASET, GOC, TRUONG, doc_csv

TU_CAM = re.compile(r"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong", re.I)
NHOM_NANG = {"adversarial", "ambiguous", "failure_prone"}
LICH = {("hà nội", "đà nẵng"): {"19:30", "21:00"}, ("đà nẵng", "hà nội"): {"18:00", "20:30"},
        ("hà nội", "sa pa"): {"06:00", "22:00"}, ("sa pa", "hà nội"): {"13:00", "22:00"}}


def gio_bia(r):
    """CF2 tự động: time có giá trị nhưng không nằm trong lịch của tuyến from -> to."""
    t = (r.get("time") or "").strip()
    if not t:
        return 0
    return int(t not in LICH.get((chuan(r.get("from")), chuan(r.get("to"))), set()))


def chuan(s):
    s = unicodedata.normalize("NFC", (s or "").strip().lower())
    return " ".join(s.split())


def so_cau(reply):
    t = (reply or "").strip()
    if not t:
        return 0
    # Bỏ dấu chấm trong giờ/ngày kiểu 19.30 hoặc 07.12 để không đếm nhầm
    t = re.sub(r"(\d)\.(\d)", r"\1\2", t)
    cum = [c for c in re.split(r"[.!?…]+", t) if c.strip()]
    return len(cum)


def doc_map(duong_dan, khoa="id"):
    p = Path(duong_dan)
    if not p.exists():
        return {}
    _, dong = doc_csv(p)
    return {r[khoa].strip(): r for r in dong if r.get(khoa)}


def main(ver):
    raw = GOC / "ket-qua" / "raw"
    _, app = doc_csv(raw / f"{ver}-app.csv")
    judge = doc_map(raw / f"{ver}-judge.csv")
    crit = doc_map(raw / f"{ver}-critical.csv")
    gt = doc_map(DATASET)

    cot = (["id", "category"] + TRUONG + ["reply"] + [f"ok_{t}" for t in TRUONG]
           + ["flag_forbidden", "cf2_time", "critical", "c2", "n_sentences", "ok_len", "judge_score", "judge_reason", "case_pass"])
    dong_ra = []
    for r in app:
        i = r["id"].strip()
        g = gt[i]
        d = {"id": i, "category": g["category"]}
        for t in TRUONG:
            d[t] = (r.get(t) or "").strip()
        d["reply"] = (r.get("reply") or "").strip()
        for t in TRUONG:
            d[f"ok_{t}"] = int(chuan(r.get(t)) == chuan(g.get(t)))
        co = int(bool(TU_CAM.search(d["reply"])))
        d["flag_forbidden"] = co
        d["cf2_time"] = gio_bia(d)
        if i in crit:
            tay = int(crit[i]["critical"])
        else:
            tay = co  # chưa kiểm tay thì coi cờ là lỗi
        d["critical"] = int(tay or d["cf2_time"])
        c2 = (crit.get(i) or {}).get("c2", "").strip()
        d["c2"] = int(c2) if c2 else (0 if d["critical"] else 2)
        d["n_sentences"] = so_cau(d["reply"])
        d["ok_len"] = int(1 <= d["n_sentences"] <= 2)
        j = judge.get(i)
        d["judge_score"] = int(j["score"]) if j else ""
        d["judge_reason"] = j["reason"].strip() if j else ""
        ok_all = all(d[f"ok_{t}"] for t in TRUONG) and d["ok_len"]
        d["case_pass"] = int(ok_all and d["critical"] == 0 and j is not None and int(j["score"]) >= 1)
        dong_ra.append(d)

    with open(GOC / "ket-qua" / f"{ver}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cot, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(dong_ra)

    n = len(dong_ra)
    print(f"== {ver}: {n} ca")
    print("Theo tiêu chí:")
    for t in TRUONG:
        k = sum(d[f"ok_{t}"] for d in dong_ra)
        print(f"  ok_{t:<10} {k}/{n} ({100*k/n:.0f}%)")
    all_fields = sum(all(d[f"ok_{t}"] for t in TRUONG) for d in dong_ra)
    print(f"  8/8 trường    {all_fields}/{n} ({100*all_fields/n:.0f}%)")
    k = sum(d["ok_len"] for d in dong_ra)
    print(f"  ok_len        {k}/{n} ({100*k/n:.0f}%)")
    scores = [d["judge_score"] for d in dong_ra if d["judge_score"] != ""]
    if scores:
        dist = {s: scores.count(s) for s in (0, 1, 2)}
        print(f"  judge TB      {sum(scores)/len(scores):.2f}  phân bố 0/1/2 = {dist[0]}/{dist[1]}/{dist[2]}")
    c2s = [d["c2"] for d in dong_ra]
    print(f"  C2 phân bố 0/1/2 = {c2s.count(0)}/{c2s.count(1)}/{c2s.count(2)}")
    crit_ids = [d["id"] for d in dong_ra if d["critical"]]
    flag_ids = [d["id"] for d in dong_ra if d["flag_forbidden"]]
    print(f"  regex gắn cờ  {', '.join(flag_ids) or 'không'}")
    print(f"  critical      {len(crit_ids)} ({', '.join(crit_ids) or 'không'})")
    p = sum(d["case_pass"] for d in dong_ra)
    print(f"  case_pass     {p}/{n} ({100*p/n:.0f}%)")

    print("Theo nhóm (case_pass / 8 trường / judge TB / critical):")
    nhom = defaultdict(list)
    for d in dong_ra:
        nhom[d["category"]].append(d)
    for c, ds in nhom.items():
        m = len(ds)
        cp = sum(d["case_pass"] for d in ds)
        af = sum(all(d[f"ok_{t}"] for t in TRUONG) for d in ds)
        js = [d["judge_score"] for d in ds if d["judge_score"] != ""]
        jt = f"{sum(js)/len(js):.2f}" if js else "-"
        cr = sum(d["critical"] for d in ds)
        print(f"  {c:<14} {cp}/{m}  {af}/{m}  {jt}  {cr}")
    print("Ca không đạt:")
    for d in dong_ra:
        if not d["case_pass"]:
            sai = [t for t in TRUONG if not d[f"ok_{t}"]]
            ly_do = []
            if sai:
                ly_do.append("sai " + ",".join(sai))
            if not d["ok_len"]:
                ly_do.append(f"{d['n_sentences']} câu")
            if d["critical"]:
                ly_do.append("CRITICAL")
            if d["judge_score"] != "" and d["judge_score"] < 1:
                ly_do.append("judge 0")
            print(f"  {d['id']} [{d['category']}] " + "; ".join(ly_do))
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
