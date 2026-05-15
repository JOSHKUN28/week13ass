def marathon_report(input_path: str, output_path: str, cutoff_threshold: str) -> dict:
    runners_list = []
    with open(input_path, 'r', encoding='utf-8') as f_in:
        for line in f_in:
            line = line.strip()
            if not line:
                continue
            name, times_raw = line.split('|')
            times = [float(t) for t in times_raw.split(',')]
            avg_time = sum(times) / len(times)
            best_time = min(times)
            worst_time = max(times)
            runners_list.append({
                "name": name,
                "avg": avg_time,
                "best": best_time,
                "worst": worst_time
            })
    runners_list.sort(key=lambda x: x["avg"])
    total_runners = len(runners_list)
    if total_runners == 0:
        return {"runners": 0, "field_avg": 0.0, "fastest": "", "slowest": "", "qualified": 0}
    field_avg = round(sum(r["avg"] for r in runners_list) / total_runners, 1)
    fastest_runner = runners_list[0]
    slowest_runner = runners_list[-1]
    fastest_str = f"{fastest_runner['name']} ({fastest_runner['avg']:.1f} min)"
    slowest_str = f"{slowest_runner['name']} ({slowest_runner['avg']:.1f} min)"
    cutoff = float(cutoff_threshold)
    qualified_count = sum(1 for r in runners_list if r["avg"] <= cutoff)
    with open(output_path, 'w', encoding='utf-8') as f_out:
        f_out.write("Marathon Results Report\n")
        f_out.write("==============================\n")
        for r in runners_list:
            f_out.write(f"{r['name']}: avg={r['avg']:.1f}min best={r['best']:.1f}min worst={r['worst']:.1f}min\n")
        f_out.write("\n")
        f_out.write(f"Field Average: {field_avg:.1f} min\n")
        f_out.write(f"Fastest:       {fastest_str}\n")
        f_out.write(f"Slowest:       {slowest_str}\n")
        f_out.write(f"Qualified (sub-{cutoff_threshold}min): {qualified_count}/{total_runners}\n")
    return {
        "runners": total_runners,
        "field_avg": field_avg,
        "fastest": fastest_str,
        "slowest": slowest_str,
        "qualified": qualified_count
    }
result = marathon_report("marathon2.txt", "marathon_report2.txt", "210")
print(result)