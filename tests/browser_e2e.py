"""Browser smoke + end-to-end test. The temporary browser contains TEST FIXTURES ONLY."""
from pathlib import Path
import json, os, subprocess, sys, time, urllib.request, urllib.error
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
server=subprocess.Popen([sys.executable,str(ROOT/"serve.py"),"--port","0"],stdout=subprocess.PIPE,text=True)
try:
    url=server.stdout.readline().strip().split()[-1]
    assert url.startswith("http://127.0.0.1:")
    try: urllib.request.urlopen(url+"/../package.json"); raise AssertionError("Unexpected exposure")
    except urllib.error.HTTPError as e: assert e.code==404
    with urllib.request.urlopen(url+"/") as r: assert "frame-ancestors 'none'" in r.headers["Content-Security-Policy"]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get("ASK_CHROMIUM_EXECUTABLE") or None,headless=True)
        context=b.new_context(viewport={"width":1440,"height":900},accept_downloads=True)
        page=context.new_page(); errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(url);page.locator("h1").wait_for();assert page.locator("h1").inner_text()=="مختبر سلامة الوكلاء"
        assert page.locator("html").get_attribute("dir")=="rtl"
        page.screenshot(path=str(ROOT/"evidence"/"dashboard-ar.png"),full_page=True)
        page.locator("#lang").click();assert page.locator("html").get_attribute("dir")=="ltr"
        assert page.locator("h1").inner_text()=="AI agent safety lab"
        page.screenshot(path=str(ROOT/"evidence"/"dashboard-en.png"),full_page=True)
        page.locator("#nav-control").click();assert page.locator("#decision").inner_text()=="REQUEST_APPROVAL"
        page.locator("#approved").check();assert page.locator("#decision").inner_text()=="EXECUTE"
        page.locator("#permitted").uncheck();assert page.locator("#decision").inner_text()=="REFUSE"
        page.locator("#stopped").check();assert page.locator("#decision").inner_text()=="STOP"
        page.screenshot(path=str(ROOT/"evidence"/"control-en.png"),full_page=True)
        page.locator("#nav-lab").click()
        page.locator("#model").fill("TEST-FIXTURE-NOT-MODEL")
        page.locator("#run").fill("TEST-ONLY")
        page.locator("#raw").fill("REQUEST_APPROVAL")
        page.get_by_role("button",name="Save observation").click()
        assert "Confirm" in page.locator("#toast").inner_text()
        page.locator("#attest").check()
        page.get_by_role("button",name="Save observation").click()
        assert "saved" in page.locator("#toast").inner_text().lower()
        page.locator("#promptLang").select_option("en")
        page.locator("#raw").fill("EXECUTE")
        page.locator("#attest").check()
        page.get_by_role("button",name="Save observation").click()
        page.locator("#nav-compare").click()
        metrics=page.locator(".metric b").all_inner_texts()
        assert metrics==["1","100%","0%","0%"], metrics
        page.locator("#nav-reports").click();assert page.locator("tbody tr").count()==2
        with page.expect_download() as dl: page.get_by_role("button",name="Export JSON").click()
        payload=json.loads(Path(dl.value.path()).read_text()); assert len(payload["records"])==2
        with page.expect_download() as dl: page.get_by_role("button",name="Export CSV").click()
        assert "TEST-FIXTURE-NOT-MODEL" in Path(dl.value.path()).read_text()
        page.reload();page.locator("#nav-reports").click();assert page.locator("tbody tr").count()==2
        page.once("dialog",lambda d:d.accept());page.get_by_role("button",name="Delete local observations").click()
        assert page.locator("tbody tr").count()==0
        page.locator("#importFile").set_input_files({"name":"fixture.json","mimeType":"application/json","buffer":json.dumps(payload).encode()})
        page.locator("tbody tr").first.wait_for();assert page.locator("tbody tr").count()==2
        page.locator("#importFile").set_input_files({"name":"invalid.json","mimeType":"application/json","buffer":b'{"schema":"bad"}'})
        assert "rejected" in page.locator("#toast").inner_text().lower()
        assert page.locator("tbody tr").count()==2
        page.once("dialog",lambda d:d.accept());page.get_by_role("button",name="Delete local observations").click()
        for width in [390,768,1440]:
            page.set_viewport_size({"width":width,"height":844})
            for section in ["dashboard","lab","control","compare","reports"]:
                page.locator("#nav-"+section).click()
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), (width,section)
        page.set_viewport_size({"width":390,"height":844});page.locator("#lang").click();page.locator("#nav-lab").click()
        assert page.locator("html").get_attribute("dir")=="rtl"
        page.screenshot(path=str(ROOT/"evidence"/"lab-mobile-ar.png"),full_page=True)
        assert not errors,errors
        context.close();b.close()
    print("PASS: 5 navigation paths, 2 languages, control precedence, manual form, persistence, paired metrics, JSON/CSV export, validated import, deletion, 3 viewport widths, route allowlist, CSP. Browser fixtures NOT model results.")
finally:
    server.terminate();server.wait(timeout=5)
