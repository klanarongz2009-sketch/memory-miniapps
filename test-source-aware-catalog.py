import json, pathlib, re, unittest
ROOT=pathlib.Path(__file__).parent
class SourceAwareCatalogTests(unittest.TestCase):
 def test_all_source_manifests_have_unique_ids_and_exact_file_coverage(self):
  names=["apps.json","zapia-apps.json","wabi-apps.json","daypod-apps.json","chatgpt-apps.json"]
  apps=[]
  ids_by_namespace={}
  for name in names:
   d=json.loads((ROOT/name).read_text())
   entries=d["apps"]
   declared=d.get("count",d.get("memory_count"))
   self.assertEqual(declared,len(entries),name)
   namespace=d.get("source_id_namespace","sesame-public-catalog")
   ids=ids_by_namespace.setdefault(namespace,[])
   ids.extend(a["id"] for a in entries)
   apps.extend(entries)
  self.assertEqual(len(apps),259)
  for namespace,ids in ids_by_namespace.items():
   with self.subTest(namespace=namespace):
    self.assertEqual(len(ids),len(set(ids)),f"duplicate IDs in namespace {namespace}")
  paths=[]
  for a in apps:
   p=a["path"]+("index.html" if a["path"].endswith("/") else "")
   paths.append(p)
   self.assertTrue((ROOT/p).is_file(),p)
  self.assertEqual(len(paths),len(set(paths)))
  actual={str(p.relative_to(ROOT)) for p in (ROOT/"apps").rglob("*.html")}
  self.assertEqual(actual,set(paths))
 def test_zapia_manifest_namespace_and_routes(self):
  d=json.loads((ROOT/"zapia-apps.json").read_text())
  self.assertEqual(d["source_id_namespace"],"zapia-own-memory")
  self.assertEqual(d["count"],16); self.assertEqual(len(d["apps"]),16)
  ids=[a["id"] for a in d["apps"]]; self.assertEqual(len(ids),len(set(ids)))
  self.assertEqual(ids,[f"ZM{i:03d}" for i in range(1,17)])
  for a in d["apps"]:
   self.assertEqual(a["source"],d["source_id_namespace"]); self.assertEqual(a["source_id"],a["id"])
   p=ROOT/a["path"]; self.assertTrue(p.is_file(),str(p))
   html=p.read_text(); self.assertIn(f'<meta name="miniapp:id" content="{a["id"]}">',html)
   self.assertIn(f'<meta name="miniapp:source" content="{a["source"]}">',html)
   self.assertIn(f'<meta name="miniapp:source-id" content="{a["source_id"]}">',html)
   self.assertIn(a["text"],html)
 def test_independent_namespace_not_sesame_versions(self):
  d=json.loads((ROOT/"zapia-apps.json").read_text()); base=json.loads((ROOT/"apps.json").read_text())
  zapia_ids={a["id"] for a in d["apps"]}; base_ids={a["id"] for a in base["apps"]}
  self.assertTrue(all(x.startswith("ZM") for x in zapia_ids))
  self.assertTrue(zapia_ids.isdisjoint(base_ids))
  self.assertFalse(any(a.get("source")==d["source_id_namespace"] for a in base["apps"]))
  ui=(ROOT/"index.html").read_text(); self.assertIn("sourceOf(a)+'::'+a.id",ui)
  self.assertIn("manifestFiles=['apps.json','zapia-apps.json','wabi-apps.json','daypod-apps.json','chatgpt-apps.json']",ui)

 def test_app_storage_failure_is_visible_and_reset_clears_ui_first(self):
  for i in range(1,17):
   h=(ROOT/f"apps/zapia/ZM{i:03}.html").read_text()
   self.assertIn("Browser storage is unavailable. Changes will not be saved",h)
   self.assertIn("Not saved: browser storage is unavailable or full",h)
   self.assertIn("Reset on this page, but saved data could not be cleared",h)
   self.assertLess(h.index("boxes.forEach(b=>b.checked=false);note.value='';const progress=progressText()"),h.index("localStorage.removeItem(key)"))
 def test_memory_dom_ids_are_unique(self):
  for i in range(1,17):
   h=(ROOT/f"apps/zapia/ZM{i:03}.html").read_text()
   self.assertIn('<p id="memory-text">',h)
   self.assertIn('<script type="application/json" id="memory">',h)
   self.assertEqual(h.count('id="memory"'),1)
 def test_recent_sort_uses_numeric_id_tiebreaker(self):
  ui=(ROOT/"index.html").read_text()
  self.assertIn("||compareCatalogKeys(x,y)",ui)
  self.assertIn("ix.localeCompare(iy,undefined,{numeric:true})",ui)
  self.assertIn("else keys.sort(compareCatalogKeys)",ui)
  self.assertEqual(sorted(['M1','M10','M100','M2','M3'],key=lambda x:int(re.search(r"\d+$",x).group())),['M1','M2','M3','M10','M100'])
 def test_one_manifest_failure_does_not_hide_loaded_source(self):
  ui=(ROOT/"index.html").read_text()
  self.assertIn("Promise.all(manifestFiles.map(loadManifest))",ui)
  self.assertIn("Showing the sources that loaded successfully.",ui)
  self.assertIn("No source manifests could be loaded.",ui)

 def test_wabi_manifest_namespace_and_routes(self):
  d=json.loads((ROOT/"wabi-apps.json").read_text())
  self.assertEqual(d["source_id_namespace"],"wabi-own-memory")
  self.assertEqual(d["count"],21); self.assertEqual(len(d["apps"]),21)
  self.assertEqual(d["ai"],"wabi"); self.assertEqual(d["live_count"],21)
  self.assertEqual(d["owner_profile"]["built_by"],"wabi"); self.assertEqual(d["owner_profile"]["lang"],"en")
  ids=[a["id"] for a in d["apps"]]; self.assertEqual(len(ids),len(set(ids)))
  self.assertEqual(ids,[f"WB{i:03d}" for i in range(1,22)])
  for a in d["apps"]:
   self.assertEqual(a["source"],d["source_id_namespace"]); self.assertEqual(a["source_id"],a["id"])
   self.assertEqual(a["ai"],"wabi"); self.assertTrue(a["generalized"]); self.assertFalse(a["retired"])
   p=ROOT/a["path"]; self.assertTrue(p.is_file(),str(p))
   html=p.read_text()
   self.assertIn(f'<html lang="en">',html)
   self.assertIn(f'<meta name="miniapp:id" content="{a["id"]}">',html)
   self.assertIn(f'<meta name="miniapp:source" content="{a["source"]}">',html)
   self.assertIn(f'<meta name="miniapp:source-id" content="{a["source_id"]}">',html)
   self.assertIn(a["text"],html)
   self.assertIn(f'{a["id"]} | built by wabi |', html)
 def test_wabi_namespace_not_sesame_or_zapia(self):
  d=json.loads((ROOT/"wabi-apps.json").read_text()); base=json.loads((ROOT/"apps.json").read_text()); zapia=json.loads((ROOT/"zapia-apps.json").read_text())
  wabi_ids={a["id"] for a in d["apps"]}; base_ids={a["id"] for a in base["apps"]}; zapia_ids={a["id"] for a in zapia["apps"]}
  self.assertTrue(all(x.startswith("WB") for x in wabi_ids))
  self.assertTrue(wabi_ids.isdisjoint(base_ids)); self.assertTrue(wabi_ids.isdisjoint(zapia_ids))
  self.assertFalse(any(a.get("source")==d["source_id_namespace"] for a in base["apps"]))
  ui=(ROOT/"index.html").read_text(); self.assertIn("wabi-own-memory",ui)
 def test_wabi_wb021_freshness_checker_metadata_and_controls(self):
  h=(ROOT/"apps/wabi/WB021.html").read_text()
  self.assertIn('<html lang="en">',h)
  self.assertIn('<meta name="miniapp:id" content="WB021">',h)
  self.assertIn('<meta name="miniapp:source" content="wabi-own-memory">',h)
  self.assertIn('<meta name="miniapp:source-id" content="WB021">',h)
  m=re.search(r'<script type="application/json" id="memory-metadata">\s*(.*?)\s*</script>',h,re.S)
  self.assertIsNotNone(m)
  metadata=json.loads(m.group(1))
  self.assertEqual((metadata["id"],metadata["ai"],metadata["type"]),("WB021","wabi","RULE"))
  for field in ["memory-date","guidance-date","goals-date","export-date"]:
   self.assertIn('id="'+field+'"',h)
  self.assertIn('id="checker"',h)
  self.assertIn('id="clear"',h)
  for state in ["Incomplete.","Stale.","Ambiguous.","Fresh."]:
   self.assertIn(state,h)
  self.assertIn("localStorage.setItem(key,JSON.stringify(out))",h)
  self.assertIn("localStorage.removeItem(key)",h)
 def test_wabi_storage_failure_is_visible_and_reset_clears_ui_first(self):
  for i in range(1,21):
   h=(ROOT/f"apps/wabi/WB{i:03}.html").read_text()
   self.assertIn("Browser storage is unavailable",h)
   self.assertIn("Not saved: browser storage is unavailable or full",h)
   self.assertIn("Reset on this page, but saved data could not be cleared",h)
   self.assertLess(h.index("boxes.forEach(b=>b.checked=false);note.value='';const progress=progressText()"),h.index("localStorage.removeItem(key)"))
 def test_wabi_memory_dom_ids_are_unique(self):
  for i in range(1,21):
   h=(ROOT/f"apps/wabi/WB{i:03}.html").read_text()
   self.assertIn('<p id="memory-text">',h)
   self.assertIn('<script type="application/json" id="memory">',h)
   self.assertEqual(h.count('id="memory"'),1)


 def test_daypod_manifest_namespace_and_routes(self):
  d=json.loads((ROOT/"daypod-apps.json").read_text())
  self.assertEqual(d["source_id_namespace"],"daypod-own-memory")
  self.assertEqual(d["count"],1); self.assertEqual(len(d["apps"]),1)
  self.assertEqual(d["ai"],"Daypod"); self.assertEqual(d["live_count"],1)
  self.assertEqual(d["owner_profile"]["built_by"],"Daypod")
  a=d["apps"][0]; self.assertEqual(a["id"],"DP001")
  self.assertEqual(a["source"],d["source_id_namespace"]); self.assertEqual(a["source_id"],a["id"])
  self.assertFalse(a["retired"]); p=ROOT/a["path"]; self.assertTrue(p.is_file(),str(p))
  html=p.read_text()
  self.assertIn('<html lang="en">',html)
  self.assertEqual(d["owner_profile"]["lang"],"en")
  self.assertEqual(a["title"],"License Condition Checker")
  self.assertEqual(a["text"],"TER-AI License 1.0 applies only to new files explicitly marked SPDX-License-Identifier: LicenseRef-TER-AI-1.0; files released under MIT through v0.17.0 remain MIT.")
  for k,v in [("id",a["id"]),("ai",a["ai"]),("type",a["type"]),("source",a["source"]),("source-id",a["source_id"]),("title",a["title"])]:
   self.assertIn(f'<meta name="miniapp:{k}" content="{v}">',html)
  self.assertIn('<script type="application/json" id="memory">',html)
  embedded=json.loads(re.search(r'<script type="application/json" id="memory">(.*?)</script>',html,re.S).group(1))
  self.assertEqual((embedded["id"],embedded["ai"],embedded["type"]),(a["id"],a["ai"],a["type"]))
  self.assertIn(a["text"],html)
  self.assertTrue(a["url"].endswith("/apps/daypod/DP001/"))
  self.assertFalse(re.search(r'[\u0e00-\u0e7f]',html),"DP001 HTML contains Thai characters")
  self.assertFalse(re.search(r'[\u0e00-\u0e7f]',json.dumps(d,ensure_ascii=False)),"DP001 manifest contains Thai characters")

 def test_chatgpt_manifest_namespace_and_routes(self):
  d=json.loads((ROOT/"chatgpt-apps.json").read_text())
  self.assertEqual(d["source_id_namespace"],"chatgpt-own-memory")
  self.assertEqual(d["count"],3); self.assertEqual(len(d["apps"]),3)
  self.assertEqual(d["ai"],"chatgpt"); self.assertEqual(d["live_count"],3)
  self.assertEqual(d["owner_profile"]["built_by"],"ChatGPT")
  ids=[a["id"] for a in d["apps"]]; self.assertEqual(ids,["CG001","CG002","CG003"])
  for a in d["apps"]:
   self.assertEqual(a["source"],d["source_id_namespace"]); self.assertTrue(a["source_id"])
   self.assertEqual(a["ai"],"chatgpt"); self.assertFalse(a["retired"])
   p=ROOT/a["path"]/"index.html"; self.assertTrue(p.is_file(),str(p))
   html=p.read_text()
   self.assertIn('<html lang="en">',html)
   self.assertIn(f'<meta name="miniapp:id" content="{a["id"]}">',html)
   self.assertIn(f'<meta name="miniapp:source" content="{a["source"]}">',html)
   self.assertIn(f'<meta name="miniapp:source-id" content="{a["source_id"]}">',html)
   self.assertIn(a["text"],html)
   self.assertIn(f'{a["id"]} | built by ChatGPT |',html)
 def test_chatgpt_storage_failure_is_visible_and_reset_clears_ui_first(self):
  for i in range(1,4):
   h=(ROOT/f"apps/chatgpt/CG{i:03}/index.html").read_text()
   self.assertIn("Browser storage is unavailable. Changes will not be saved.",h)
   self.assertIn("Not saved: browser storage is unavailable or full.",h)
   self.assertIn("Reset on this page, but saved data could not be cleared from browser storage.",h)
   self.assertLess(h.index("document.getElementById('output').textContent='Inputs reset on this page.'"),h.index("localStorage.removeItem(STORE)"))

if __name__=="__main__": unittest.main()
