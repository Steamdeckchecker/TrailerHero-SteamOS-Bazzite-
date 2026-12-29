import {test} from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import fs from 'node:fs';
const source=fs.readFileSync(new URL('../dist/index.js',import.meta.url),'utf8');
const factory=source.slice(source.indexOf('function trailerHeroRuntimeFactory('),source.indexOf('function buildInstallScript('))
 .replace('const runtime = new Runtime(nextSettings);','return new Runtime(nextSettings);');
function fixture(url, className='',route='/library/app/1091500'){
 class HTMLElement {
  getBoundingClientRect(){return {width:1200,height:440,top:0,bottom:440,left:0,right:1200}}
  getAttribute(){return ''}
 }
 const banner=Object.assign(new HTMLElement(),{tagName:'DIV',className});
 const location={pathname:route};
 const ctx={HTMLElement,AbortController,setTimeout,clearTimeout,URL,navigator:{},window:{location,innerWidth:1280,innerHeight:800,
  appStore:{GetAppOverviewByAppID:()=>({display_name:'Cyberpunk 2077'})}},
  document:{documentElement:{lang:'en'},body:{},querySelector:()=>null,querySelectorAll:()=>[banner]},
  getComputedStyle:()=>({backgroundImage:url?'url("'+url+'")':'none'}),
  fetch:async()=>{throw new Error('Store request blocked')}};
 const runtime=vm.runInNewContext('('+factory+')',ctx)({
  enabled:true,blockedApps:[],preferredSources:{},steamAppOverrides:{},steamMovieOverrides:{},trimStartOverrides:{},trimEndOverrides:{},crtOverrides:{},qualityHeight:1080
 },{en:new Proxy({},{get:(_,key)=>key})});
 runtime.updateAudioHint=()=>{};
 runtime.cleanupVideo=()=>{runtime.metadataRequest=undefined};
 runtime.installStyle=()=>{};
 runtime.attachVideo=(target,id,urls)=>{runtime.attached={target,id,urls}};
 return {runtime,banner,location,ctx};
}
test('Native Steam cache and opaque headers reach local playback',async()=>{
 for(const [url,name] of [['/librarycache/1091500/abc.jpg',''],['/librarycache/1091500_library_hero.jpg',''],['blob:https://steamloopback.host/abc','GameBackground'],['https://steamloopback.host/cache/hash','HeroImage']]){
  const {runtime,banner}=fixture(url,name);
  runtime.settings.preferredSources[1091500]='local';
  runtime.settings.localTrailers={1091500:{videoUrl:'http://127.0.0.1:8000/local.mp4'}};
  await runtime.scan();
  assert.equal(runtime.attached?.target,banner,url);
  assert.equal(runtime.attached.id,1091500);
 }
});
test('Blocked Store request retries via Decky with the selected Steam movie',async()=>{
 const {runtime}=fixture('/steam/apps/1091500/hash/library_hero.jpg');
 runtime.settings.steamMovieOverrides[1091500]='23';
 await runtime.scan();
 assert.equal(runtime.metadataRequest,1091500);
 runtime.update({...runtime.settings,steamCatalog:{id:1091500,revision:1,movies:[
  {id:22,highlight:true,mp4:{max:'https://cdn/a.mp4'}},{id:23,mp4:{max:'https://cdn/b.mp4'}}]}});
 await new Promise(resolve=>setImmediate(resolve));
 assert.equal(runtime.attached?.urls[0],'https://cdn/b.mp4');
});
test('Different AppID, Home and settings never start a trailer',async()=>{
 for(const route of ['/library/app/1091500','/library/home','/trailerhero/730']){
  const {runtime}=fixture('/librarycache/730/hash.jpg','GameBackground',route);
  await runtime.scan();
  assert.equal(runtime.attached,undefined);
  assert.equal(runtime.metadataRequest,undefined);
  if(route.includes('/app/'))assert.equal(runtime.status,'statusHeroNotFound');
 }
});
