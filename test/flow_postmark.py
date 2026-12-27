import json
from playwright.sync_api import expect


def run(p, narrow, snap, out):
    el = p.locator
    def click(q):
        el(q).click()
    def download():
        with p.expect_download() as f:
            click('#saveJSON')
        return json.loads(f.value.path().read_text(encoding="utf8"))
    expect(el("#state")).to_have_text("Completed")
    expect(el("#code")).to_have_text("GIFT-BIK-0042")
    expect(el("#letter mark")).to_have_count(3)
    expect(el("#tags span")).to_have_text(["BIK","CHM","PUP"])
    assert download()['output']['niceScore'] == 92
    p.evaluate("document.fonts.ready")
    p.evaluate("window.scrollTo(0,0)")
    snap("letter",{"letter":"#envelope","tags":"#tags","who":"#who","score":"#score","ticket":".ticket","history":"#history","try":"#sandbox"})
    click("#history")
    expect(el("#runLabel")).to_contain_text("postmark-L-0042-15b5abdf")
    assert el("#evidence img").evaluate("img=>img.naturalWidth") == 1840
    el("#evidence").evaluate("n=>n.scrollTop=n.scrollHeight")
    snap("history",{"img":"#evidence img"})
    p.keyboard.press('Escape')
    click("#sandbox")
    expect(el("#state")).to_have_text("Simulation")
    expect(el("#history")).to_be_hidden()
    expect(el("#code")).to_have_text("GIFT-BIK-0042")
    click("#process")
    p.evaluate("window.scrollTo(0,0)")
    snap("reorder",{"child":"#child","words":"#words","sort":"#process","code":"#code","score":"#score"})
    el("#child").select_option("Bo")
    expect(el("#saveJSON")).to_be_disabled()
    click("#process")
    expect(el("#score")).to_have_text("50")
    expect(el("#code")).to_have_text("COAL-0042")
    p.evaluate("window.scrollTo(0,0)")
    snap("coal",{"code":"#code","who":"#who"})
    result=download()
    assert result['status']=='SIMULATION' and result['output']['niceScore']==50
    el('#words').fill('A snowflake')
    click('#process')
    expect(el('#feedback')).to_contain_text("Include")
    expect(el('#saveJSON')).to_be_disabled()
    click('.matches button:nth-child(3)')
    el('#number').fill('oops')
    click('#process')
    expect(el('#feedback')).to_contain_text("digits")
    el('#number').fill('L-00007349')
    el("#child").select_option("Ada")
    click("#process")
    expect(el("#code")).to_have_text("GIFT-KIT-00007349")
    snap("kite")
    click('#saved')
    expect(el('#state')).to_have_text('Completed')
    assert download()['output']['giftCode']=='GIFT-BIK-0042'
