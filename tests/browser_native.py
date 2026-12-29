from imageio_ffmpeg import get_ffmpeg_exe
import shutil, io, os
from PIL import Image
from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess
from base64 import b64encode
baseline = os.getenv('CHECK_BASELINE')
src=Path(baseline or 'dist/index.js').read_text()
def section(a,b):return src[src.index(a):src.index(b,src.index(a))]
js=section('const DEFAULT_SETTINGS =','const DEFAULT_TRIM_START_SECONDS')+section('const TRANSLATIONS =','function normalizeLocale(')+section('function trailerHeroRuntimeFactory(','function buildInstallScript(')
subprocess.run([get_ffmpeg_exe(),'-loglevel','error','-y','-f','lavfi','-i','color=c=red:size=320x180:rate=10,drawbox=x=0:y=0:w=iw:h=ih:color=lime:t=8','-t','5','-c:v','libvpx','/tmp/179.webm'],check=True)
video='data:video/webm;base64,'+b64encode(Path('/tmp/179.webm').read_bytes()).decode()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),args=['--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required'])
 page=b.new_page(viewport={'width':1280,'height':800})
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.route('https://steamloopback.host/**',lambda r:r.fulfill(content_type='text/html',body='<html lang="de"><body style="margin:0"><div id="game" style="background:yellow;height:100vh;position:relative;z-index:500">Steam</div><div style="height:600px"></div></body></html>'))
 page.goto('https://steamloopback.host/routes/library/app/1091500')
 page.evaluate('url=>{'+js+'''\nwindow.url=url; window.fetch=async()=>({ok:true,text:async()=>JSON.stringify({4084710:{data:{movies:[{id:15,name:"Rayman",mp4:{max:"https://cdn.test/demo.webm"}}]}}})});
 window.appStore={GetAppOverviewByAppID:id=>({display_name:id===1091500?"Cyberpunk 2077":"Rayman"})};
 trailerHeroRuntimeFactory({...DEFAULT_SETTINGS,defaultAudio:'trailer',logoAssistEnabled:false,delaySeconds:0.1,preferredSources:{1091500:'local'},localTrailers:{1091500:{videoUrl:url,title:"Cyberpunk"}},trimStartOverrides:{1091500:0,4084710:0},trimEndOverrides:{1091500:0,4084710:0}},TRANSLATIONS)}''',video)
 page.route('https://cdn.test/**',lambda r:r.fulfill(content_type='video/webm',body=Path('/tmp/179.webm').read_bytes()))
 try:
  for app in [1091500,4084710]:
   if app==4084710:
    page.evaluate("""()=>{document.getElementById('game').style.background='blue';history.pushState({},'', '/library/app/4084710');return window.__trailerHeroRuntime.scan()}""")
   page.wait_for_function("""id=>{const el=document.querySelector('#trailerhero-route-banner');const v=el?.querySelector('video');return el?.dataset.appid===String(id)&& v && v.currentTime>0 && !v.paused && +getComputedStyle(v).opacity>.9 && getComputedStyle(v).visibility==='visible'}""",arg=app,timeout=5000)
   assert page.evaluate("""()=>document.querySelectorAll("video").length===1 && document.elementFromPoint(500,200).id==="game" && window.__trailerHeroRuntime.trailerAudioEnabled""")
   rgb=Image.open(io.BytesIO(page.screenshot())).convert("RGB").getpixel((640,200))
   print("Screen pixel",app,rgb,flush=True)
   if baseline:
    assert rgb[0]>200 and rgb[1]>200 and rgb[2]<30, "expected old banner behind yellow page"
    break
   assert rgb[0]>130 and rgb[1]<40 and rgb[2]<40, "video obscured"
   assert page.evaluate('window.__trailerHeroRuntime.snapshot().videoInfo.includes("320×180")')
   print(app,page.evaluate("""()=>{const r=window.__trailerHeroRuntime,v=r.currentVideo;return [r.status,r.trailerAudioEnabled,v.getBoundingClientRect().height,document.querySelectorAll('video').length,document.elementFromPoint(500,200).id]}"""))
  if baseline:
   print("1.7.9 reproduced: decoded frames hidden behind the page")
   raise SystemExit(0)
  # Keep the actual controls in the same nested stacking context as the art.
  page.evaluate("""()=>{const game=document.getElementById('game');
   game.insertAdjacentHTML('beforeend',`
    <div id="header" style="position:absolute;right:5%;top:3%;height:6vh;width:22vw;background:cyan">12:23</div>
    <div id="times" style="position:absolute;left:12%;top:75%;width:30%;height:6%;background:cyan">Spielzeit</div>
    <button id="play" style="position:absolute;left:55%;top:73%;width:20%;height:8%;background:cyan" onclick="this.dataset.hit='yes'">Spielen</button>
    <div id="Footer" style="position:absolute;right:8%;bottom:0;height:8vh;width:18vw;background:cyan">Zurück</div>
   `)}""")
  def verify_ui():
   img=Image.open(io.BytesIO(page.screenshot())).convert('RGB')
   for name in ['header','times','play','Footer']:
    box=page.locator('#'+name).bounding_box()
    rgb=img.getpixel((int(box['x']+box['width']*.85),int(box['y']+box['height']*.65)))
    assert rgb[0]<50 and min(rgb[1:])>190,(name,rgb)
   assert img.getpixel((640,200))[0]>130
   assert page.evaluate('document.elementFromPoint(800,610).id==="play"')
   print('Header, play button, playtime, footer and trailer visible together')
  verify_ui()
  page.evaluate("""()=>{const canvas=document.createElement('canvas');canvas.id="art";canvas.style.cssText="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;background:yellow";
   document.querySelector('#game').prepend(canvas);return window.__trailerHeroRuntime.scan()}""")
  page.wait_for_selector('#art[data-th-art-image]')
  verify_ui()
  page.evaluate("""()=>{document.querySelectorAll('#art,#header,#Footer,#times,#play').forEach(el=>el.remove())}""")
  for full in [True,False]:
   page.evaluate("""full=>{const r=window.__trailerHeroRuntime;r.update({...r.settings,nativeFullscreen:full})}""",full)
   for width,height in [(1024,640),(1280,800),(1920,1080)]:
    page.set_viewport_size({"width":width,"height":height})
    page.wait_for_function("ratio=>Math.abs(document.querySelector('video').getBoundingClientRect().height-innerHeight*ratio)<1",arg=1 if full else .83)
    picture=Image.open(io.BytesIO(page.screenshot())).convert('RGB')
    rect=page.locator('video').bounding_box()
    scale=min(rect['width']/320,rect['height']/180)
    cx,cy=rect['x']+rect['width']/2,rect['y']+rect['height']/2
    for dx,dy in [(0,-86),(0,86),(-156,0),(156,0)]:
     r,g,bv=picture.getpixel((round(cx+dx*scale),round(cy+dy*scale)))
     assert g>115 and r<55 and bv<55, (width,height,dx,dy,r,g,bv)
    print('All four video edges visible',width,height,rect)
  page.evaluate("""()=>{document.body.insertAdjacentHTML('beforeend','<header id="header" style="position:fixed;top:0;height:60px"></header><footer id="Footer" style="position:fixed;bottom:0;height:80px"></footer><button style="position:absolute;top:720px;width:180px;height:60px">Spielen</button>')}""")
  page.wait_for_function('()=>document.querySelector("video").getBoundingClientRect().bottom===720')
  page.evaluate('document.querySelector("button").remove()')
  page.wait_for_function('()=>document.querySelector("video").getBoundingClientRect().bottom===1000')
  page.evaluate('window.scrollTo(0,580)')
  page.wait_for_function('()=>document.querySelector("video").getBoundingClientRect().top<0')
  page.set_viewport_size({'width':1024,'height':640})
  page.evaluate('window.scrollTo(0,600)')
  page.wait_for_function('document.querySelector("video").getBoundingClientRect().bottom<0',timeout=2000)
  page.evaluate("""()=>{history.pushState({},'','/library/home');return window.__trailerHeroRuntime.scan()}""")
  assert page.locator('#trailerhero-route-banner,video').count()==0
  page.evaluate("""()=>{history.pushState({},'','/library/app/1091500/achievements');return window.__trailerHeroRuntime.scan()}""")
  assert page.locator('#trailerhero-route-banner,video').count()==0
  assert page.locator('[data-th-art-root],[data-th-art-image]').count()==0
  page.evaluate('window.__trailerHeroRuntime.destroy()')
  assert not errors,errors
  print('scroll, Home, achievements, unload OK')
 finally:
  print(errors,page.evaluate('window.__trailerHeroRuntime?.status'))
  b.close()
