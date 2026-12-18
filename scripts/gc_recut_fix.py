import json
f = "content/grandcanyon/shorts_p3_spec.json"; d = json.load(open(f))
for it in d["items"]:
    if it["id"] == "gs24" and "page_20211208182809" in it["imgs"][0]:
        o = it["imgs"]; it["imgs"] = [o[1], o[2], o[0], o[3]]; print("gs24 reordered", it["imgs"])
json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)
