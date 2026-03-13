import json
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

with open("sprint_data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

company = data["company"]
sprint = data["sprint"]
tasks = data["tasks"]
bugs = data["bugs"]
metrics = data["metrics"]
next_goals = data["next_sprint_goals"]

done = [t for t in tasks if t["status"] == "done"]
in_progress = [t for t in tasks if t["status"] == "in_progress"]
blocked = [t for t in tasks if t["status"] == "blocked"]
not_started = [t for t in tasks if t["status"] == "not_started"]

completion_rate = round(len(done) / len(tasks) * 100)
velocity_rate = round(sprint["velocity_completed"] / sprint["velocity_planned"] * 100)

today = datetime.today().strftime("%d.%m.%Y")

lines = []
lines.append(f"Konu: {sprint['name']} - Haftalık Durum Raporu")
lines.append(f"Tarih: {today}")
lines.append(f"Ekip: {sprint['team']}")
lines.append("")
lines.append("Merhaba,")
lines.append("")
lines.append(f"{sprint['name']} ({sprint['start_date']} – {sprint['end_date']}) tamamlandı.")
lines.append("Aşağıda sprint özeti ve öne çıkan başlıklar yer almaktadır.")
lines.append("")
lines.append("─" * 55)
lines.append("SPRINT ÖZETİ")
lines.append("─" * 55)
lines.append(f"  Planlanan Velocity  : {sprint['velocity_planned']} puan")
lines.append(f"  Tamamlanan Velocity : {sprint['velocity_completed']} puan  (%{velocity_rate})")
lines.append(f"  Görev Tamamlanma    : {len(done)}/{len(tasks)} görev  (%{completion_rate})")
lines.append("")
lines.append("─" * 55)
lines.append("GÖREV DURUMU")
lines.append("─" * 55)

lines.append(f"\n  [OK] Tamamlanan ({len(done)} gorev):")
for t in done:
    lines.append(f"      [{t['id']}] {t['title']}  ({t['story_points']} puan) - {t['assignee']}")

if in_progress:
    lines.append(f"\n  [~] Devam Eden ({len(in_progress)} gorev):")
    for t in in_progress:
        lines.append(f"      [{t['id']}] {t['title']}  ({t['story_points']} puan) - {t['assignee']}")

if blocked:
    lines.append(f"\n  [!] Engelli ({len(blocked)} gorev):")
    for t in blocked:
        blocker_note = f" | Engel: {t.get('blocker', 'Belirtilmedi')}"
        lines.append(f"      [{t['id']}] {t['title']}  ({t['story_points']} puan) - {t['assignee']}{blocker_note}")

if not_started:
    lines.append(f"\n  [ ] Baslanmadi ({len(not_started)} gorev):")
    for t in not_started:
        lines.append(f"      [{t['id']}] {t['title']}  ({t['story_points']} puan) - {t['assignee']}")

lines.append("")
lines.append("─" * 55)
lines.append("HATA (BUG) DURUMU")
lines.append("─" * 55)
fixed_bugs = [b for b in bugs if b["status"] == "fixed"]
open_bugs = [b for b in bugs if b["status"] == "open"]
lines.append(f"  Çözülen : {len(fixed_bugs)} hata")
for b in fixed_bugs:
    lines.append(f"      [{b['id']}] {b['title']}  (Önem: {b['severity'].upper()}) — {b['assignee']}")
lines.append(f"  Açık    : {len(open_bugs)} hata")
for b in open_bugs:
    lines.append(f"      [{b['id']}] {b['title']}  (Önem: {b['severity'].upper()}) — {b['assignee']}")

lines.append("")
lines.append("─" * 55)
lines.append("KALİTE METRİKLERİ")
lines.append("─" * 55)
lines.append(f"  Kod Kapsama Oranı      : %{metrics['code_coverage_percent']}")
lines.append(f"  Deploy Sayısı          : {metrics['deployment_count']}")
lines.append(f"  Ekip Memnuniyet Skoru  : {metrics['team_satisfaction_score']} / 5.0")

lines.append("")
lines.append("─" * 55)
lines.append("SONRAKİ SPRINT HEDEFLERİ")
lines.append("─" * 55)
for goal in next_goals:
    lines.append(f"  • {goal}")

lines.append("")
lines.append("─" * 55)
lines.append("Bilgilerinize sunariz.")
lines.append(f"{sprint['team']} - {company}")
lines.append("─" * 55)

report = "\n".join(lines)

with open("email_draft.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("Rapor başarıyla oluşturuldu: email_draft.txt")
print(report)
