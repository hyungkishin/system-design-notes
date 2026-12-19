'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(require('node:path').resolve(__dirname,'../docs/ko/index.html'),'utf8');
const script=source.split('<script>')[1].split('</script>')[0];
const data=JSON.parse(source.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const {chapters,supplements,concepts,metrics,relations}=data;
// Only the event, focus and navigation methods used by the standalone reader.
// This exercises its real script and data, without a browser layout engine.
const handlers = {}, els = {};
const filters = ['all','article','concept','metric'].map(x => obj('filter'+x,{dataset:{filter:x}}));
function obj(id, props={}) {
  const classes = new Set();
  els[id] = {
    value:'', textContent:'', innerHTML:'',
    setAttribute(k,v){this[k]=v},
    removeAttribute(k){delete this[k]},
    addEventListener(k,v){handlers[id+k]=v},
    classList:{
      toggle(k,on){if(on) classes.add(k); else classes.delete(k)},
      contains(k){return classes.has(k)}
    },
    focus(){}, select(){},
    querySelector(){return null},
    querySelectorAll(){return []},
    ...props
  };
  return els[id];
}
for (const id of ['content','browser','list','print','toggle','data','find','status']) obj(id);
els.list.querySelector=function(selector){
 if(selector!=='a')return null;
 const match=this.innerHTML.match(/href="(#s-[^"]+)"/);
 if(!match)return null;
 return {click(){ctx.location.hash=match[1];handlers.hashchange()}};
};
els.data.textContent = JSON.stringify(data);
const ctx=vm.createContext({
  document:{getElementById:x=>els[x],querySelectorAll:s=>filters,addEventListener(k,v){handlers[k]=v}},
  window:{scrollTo(){},addEventListener(k,v){handlers[k]=v}},matchMedia(){return {matches:true}},location:{hash:''}
});
vm.runInContext(script,ctx);
function go(id){ctx.location.hash='#s-'+id;handlers.hashchange();return els.content.innerHTML}
function search(q,f=0){els.find.value=q;filters[f].onclick();return els.list.innerHTML}

const all=[...chapters,...supplements,...concepts,...metrics], art=[...chapters,...supplements];
let count=0,reverse=0,edge=0,searches=0;
const ids=new Set(all.map(x=>x.id));
const esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
const hit=(text,id)=>text.includes('href="#s-'+id+'"');
for(const x of all) {
  const txt=go(x.id);
  assert(txt.includes('<h1>'+esc(x.title||x.term)+'</h1>'),x.id+' title');
  assert(!txt.includes('undefined'),x.id+' undefined');
  for(const [,id] of txt.matchAll(/href="#s-([^"]+)"/g)){
    assert(ids.has(id),'unknown ref '+id);count++;
  }
  if(x.title){
    for(const r of relations.filter(r=>r.example===x.id)) {
      assert(hit(txt,r.from)&&hit(txt,r.to)&&txt.includes(esc(r.reason)),x.id+' evidence');
    }
    assert(txt.includes(esc(x.answer))&&txt.includes(esc(x.test))&&txt.includes(esc(x.expect)),x.id+' missing QA');
    if(x.figure) assert(txt.includes(esc(x.figure.url))&&txt.includes(esc(x.figure.caption)),x.id+' figure');
    for(const ref of x.sources)assert(txt.includes(esc(ref.url)),x.id+' source '+ref.url);
    for(const id of [...x.concepts,...x.metrics,...x.related])assert(hit(txt,id),x.id+' link '+id);
    for(const a of art.filter(a=>a.related.includes(x.id))) {assert(hit(txt,a.id),x.id+' reverse '+a.id);reverse++;}
  }else{
    assert(txt.includes(esc(x.definition))&&txt.includes(esc(x.caution)),x.id+' content');
    for(const a of art.filter(a=>a.concepts.includes(x.id)||a.metrics.includes(x.id))){
      assert(hit(txt,a.id),x.id+' reverse '+a.id);reverse++;
    }
    for(const r of relations.filter(r=>r.from===x.id||r.to===x.id)){
      const other=r.from===x.id?r.to:r.from;
      assert(hit(txt,other)&&hit(txt,r.example)&&txt.includes(esc(r.reason)),x.id+' relation '+other);
      const row=txt.split('<div class="flow">').find(line=>line.split('</div>')[0].includes(esc(r.reason)));
      const from=concepts.find(c=>c.id===r.from),to=concepts.find(c=>c.id===r.to);
      assert(row.includes('>'+esc(from.term)+'</')&&row.indexOf('>'+esc(from.term)+'</') < row.indexOf('>'+esc(to.term)+'</'),x.id+' wrong direction '+other);
      edge++;
    }
  }
  for(const q of [x.title||x.term,x.en,...(x.aliases||[]),...(x.keywords||[])].filter(Boolean)){
   const result=search(q,x.title?1:x.en?2:3);
   assert(hit(result,x.id),q+' query '+x.id);
   searches++;
   if(x.aliases) for(const a of art.filter(a=>a.concepts.includes(x.id))){
     assert(hit(search(q,1),a.id),q+' search via concept '+a.id);searches++;
   }
  }
}
assert.equal(edge,2*relations.length);
for(const q of ['2권 1장 근접성','2권 01장 근접성'])assert(hit(search(q),'16'));
assert(hit(search('전자지갑',1),'27'));
assert(hit(search('Chandra',1),'cha'));
assert(hit(search('IDEMPOTENCY KEY',2),'idem'));
assert(search('검색결과가없음').includes('일치하는 항목이 없습니다'));
assert(go('invalid-key-xyz').includes(chapters[0].title));
assert.equal(vm.runInContext("external({url:'javascript:alert(0)',label:'<iframe>'})",ctx),'&lt;iframe&gt;');
const press=(key,target=els.find,isComposing=false)=>handlers.keydown({key,preventDefault(){},target,isComposing});
press('/',{}); assert.equal(els.toggle['aria-expanded'],'true');
search('멱등성',2);press('Enter',els.find,true);assert.equal(ctx.location.hash,'#s-invalid-key-xyz');
press('Enter');assert.equal(ctx.location.hash,'#s-idem');assert.equal(els.toggle['aria-expanded'],'false');
press('/',{});press('Escape');assert.equal(els.find.value,'');press('Escape');assert.equal(els.toggle['aria-expanded'],'false');
console.log({nodes:all.length,links:count,reverse,edge,searches,status:'PASS'});
