import {test} from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import {readFileSync} from 'node:fs';
const src=readFileSync(new URL('../dist/index.js',import.meta.url),'utf8');
const section=(start,end)=>src.slice(src.indexOf(start),src.indexOf(end,src.indexOf(start)));
for(const max of [3,2,1]) test('Decky API '+max+' mount and cleanup',()=>{
 const timers=new Set(),routes=new Set(),versions=[];
 const jsx=(type,props)=>({type,props});
 const env={console, navigator:{language:'de'}, location:{pathname:'/'}, document:{documentElement:{lang:"de"},querySelectorAll:()=>[]},
  SP_REACT:{Component:class{}}, SP_JSX:{jsx,jsxs:jsx},DFL:{},
  addEventListener(){},removeEventListener(){},setTimeout,clearTimeout,
  setInterval:()=>{const t={};timers.add(t);return t},clearInterval:t=>timers.delete(t),
  __DECKY_SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED_deckyLoaderAPIInit:{
   connect(v,name){versions.push(v);assert.equal(name,'TrailerHero');if(v>max)throw Error();
    return {_version:v,callable:()=>async()=>({}),routerHook:{addRoute:r=>routes.add(r),removeRoute:r=>routes.delete(r)}}}
  }};
 env.window=env;
 const plugin=vm.runInNewContext(src.replace('export { index as default };','index()'),env);
 assert.equal(versions.at(-1),max);assert.equal(plugin.name,'TrailerHero');assert.equal(routes.size,1);
 plugin.onDismount();assert.equal(routes.size,0);assert.equal(timers.size,0);
});
test('Game menu and screensaver with renamed Steam variables',()=>{
 class Menu{GetTargetApps(){} render(){return null}}
 const settings={clientSettings:{screensaver_current_id:'TrailerHero'}}, service={GetActiveState(){},ForceScreensaver(){}};
 const env={window:{DFLModules:{findVar:f=>[Menu,settings,service].find(f)}},DFL:{}};
 const old=Menu.prototype.render;
 const mod=vm.runInNewContext(section('function tryInstallTrailerHeroContextMenu','function trailerHeroOptionalCall')+';({nativeScreensaverModules,tryInstallTrailerHeroContextMenu})',env);
 assert.equal(mod.nativeScreensaverModules().settings,settings);assert.equal(mod.nativeScreensaverModules().service,service);
 const patch=mod.tryInstallTrailerHeroContextMenu();assert.notEqual(Menu.prototype.render,old);
 patch.unpatch();assert.equal(Menu.prototype.render,old);
});
test('Library, collections, responsive images, shortcuts and stale artwork',()=>{
 class HTMLElement{getBoundingClientRect(){return {width:1200,height:430,top:0,left:0,right:1200,bottom:430}} getAttribute(){return ''}}
 const target=new HTMLElement(), node=Object.assign(new HTMLElement(),{tagName:'IMG',parentElement:{tagName:'PICTURE',parentElement:target},currentSrc:'https://cdn/steam/apps/42/library_hero.jpg'});
 const location={pathname:'/library/app/42'};
 const env={HTMLElement,window:{innerWidth:1280,innerHeight:800,location},document:{body:{},querySelector:()=>null,querySelectorAll:()=>[node]},getComputedStyle:()=>({})};
 const mod=vm.runInNewContext(section('function getGameDetailsRouteAppId','function normalizeActionText')+';({isProbablyGameDetailsPage,findHeroCandidate})',env);
 for(const path of ['/library/app/42','/routes/library/42','/library/collection/abc/app/42','/library/collection/abc/42']){
  location.pathname=path;assert.ok(mod.isProbablyGameDetailsPage(),path);assert.equal(mod.findHeroCandidate().element,target);
 }
 for(const path of ['/library/home','/library/app/43','/library/app/42/achievements','/store/app/42','/trailerhero/42']){
  location.pathname=path;assert.equal(mod.isProbablyGameDetailsPage(),false,path);
 }
 location.pathname='/library/app/3999999999';node.currentSrc='/config/grid/3999999999_hero.png';assert.ok(mod.isProbablyGameDetailsPage());
});
test('Bulk selection keeps names intact and ignores remote games',()=>{
 const script=vm.runInNewContext(section('const script = String.raw','const result = await this.withTimeout(evalInBigPicture(script)')+'script',{installedOnly:true,shortcutsOnly:false});
 const result=vm.runInNewContext(script,{window:{appStore:{allApps:[{appid:12,display_name:'Assassins   Odyssey | Steam',bIsInstalled:true},{appid:13,display_name:'Other',bIsInstalled:false}]}}});
 assert.equal(result.apps.length,1);assert.equal(result.apps[0].title,'Assassins Odyssey');
});
