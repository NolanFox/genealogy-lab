// Offline logic checks using the built-in Node test tools and a small document stub.
const assert=require("node:assert/strict");
const fs=require('node:fs'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'search.html'),'utf8');
const script=html.split('<script>')[1].split('</script>')[0];
class Element {
 constructor(){this.children=[];this.value='';this.textContent=''}
 focus(){} scrollIntoView(){}
 append(n){this.children.push(n)}
 replaceChildren(){this.children=[]}
 text(){return this.textContent+' '+this.children.map(v=>v.text()).join(' ')}
 setAttribute(k,v){this[k]=v}
}
const nodes=Object.fromEntries([...html.matchAll(/ id="([a-z]+)"/g)].map(m=>[m[1],new Element]));
const document={getElementById:id=>nodes[id],createElement:tag=>new Element};
const context=require('node:vm').createContext({document});
const records=require('node:vm').runInContext(script+'\nJSON.stringify(rows)',context);
const published=JSON.parse(records),locators=new Map(published.map(r=>[r[0],r[3]]));
const {q,reset,results,next,prev,town,book,count,tray}=nodes;
const button=el=>el.children[1].children.at(-1);
const keys=()=>results.children.map(el=>button(el)['aria-label'].split(' ').at(-1));
function type(s){q.value=s;q.oninput()}
function total(n){assert(count.textContent.includes('of '+n.toLocaleString('en-US')+' entries'),count.textContent)}
total(1926);
nodes.avrum.onclick();assert.equal(town.value,'');
assert.deepEqual(keys(),['619-033','205-0034','205-0727','205-1012']);
button(results.children[0]).onclick();
type('וויש');
assert(keys().includes('205-0034'));
button(results.children[keys().indexOf('205-0034')]).onclick();
reset.onclick();
assert.equal(tray.children.length,2);
assert(tray.text().includes('Хуновичъ'));
assert(tray.text().includes('אברהם'));
assert(button(results.children[0]).disabled);
button(tray.children[0]).onclick();
assert.equal(tray.children.length,1);
nodes.clear.onclick();assert.equal(tray.children.length,0);
nodes.date.onclick();assert.equal(town.value,'');total(5);assert(keys().includes('205-1097'));
reset.onclick();town.value='Buki';town.onchange();total(1349);
book.value='S';book.onchange();total(1089);
type('205-0210');assert(count.textContent.endsWith('1 entry'));assert(results.text().includes('[к/н]'));
reset.onclick();
for(const [needle,id] of [['Gukaylo','619-108'],['Gukailo','619-108'],['B71','656-'],['В71','656-'],['389','646-380'],['Арiй Гук','205-0210'],['אברהם וויש','205-0034']]){
 type(needle);
 assert(keys().join(' ').includes(id),needle+' '+keys());
 if(needle.includes('71'))total(2);
}
type('no-result-here');assert.equal(keys().length,0);
reset.onclick();
for(const direction of [next,prev]){
 const received=[],order=[...locators.keys()];
 while(true){
  const ids=keys();
  if(direction===next)received.push(...ids);else received.unshift(...ids);
  ids.forEach((id,i)=>{
   const u=new URL(results.children[i].children[1].children[2].href);
   assert.equal(u.origin,'https://commons.wikimedia.org');
   assert.equal(u.searchParams.get('page'),locators.get(id));
   assert(u.searchParams.get('title').startsWith('File:ДАКО_1-129-'+id.split('-')[0]+'.'));
  });
  assert(received.length<=order.length&&ids.length>0);
  if(direction.disabled)break;
  direction.onclick();
 }
 assert.deepEqual(received,order);
}
console.log('All 1,926 names in both directions, page links, searches and comparison checks passed.');

// Re-run each original name query against its own row. A hit is an address,
// not a verdict on the name, its transliteration, or an individual.
const replay = require('node:vm').runInContext(`
 (()=>{
 const keys=Object.keys(pairs), out={total:0,current:0,selected:0,expanded:0,ambiguous:[]};
 for (const id of keys){
   const terms=pairs[id][0].trim().toLowerCase().split(/\\s+/);
   const e=records.find(x=>x.r[0]===id);
   out.total++;
   if(terms.every(t=>matches({...e,texts:e.texts.slice(0,1),keys:e.keys.slice(0,1)},t)))out.current++;
   if(terms.every(t=>matches(e,t)))out.selected++;
   const hits=records.filter(r=>matchSource(r,terms));
   if(hits.includes(e))out.expanded++;
   if(hits.length>1)out.ambiguous.push([id,hits.map(r=>r.r[0])]);
 }
 return JSON.stringify(out)
 })()`,context);
assert.deepEqual(JSON.parse(replay),{total:260,current:61,selected:63,expanded:260,
 ambiguous:[['619-069',['619-069','619-123']]]});
console.log('First-pass queries',replay);
nodes.meer.onclick();
assert.deepEqual(keys(),['619-069','619-123']);
assert(!results.children[0].text().includes('word boundaries'));
assert.match(results.children[1].text(),/word boundaries/);
type('Meerovich Meer Medzhibovskiy');assert.deepEqual(keys(),['619-069','619-123']);
assert.match(results.children[1].text(),/word boundaries/);
assert(require('node:vm').runInContext("distinctWords('Meerovich Meer',['meer','meerovich'])",context));
assert(!require('node:vm').runInContext("distinctWords('Avrum Meerovich',['meer','meerovich'])",context));
reset.onclick();nodes.srul.onclick();assert.deepEqual(keys(),['619-108']);
assert.match(results.text(),/earlier draft/);
type('Borukh Gukaylo');assert.deepEqual(keys(),['619-108']);
type('Srul Borukh Gukaylo');assert.deepEqual(keys(),['619-108']);assert.match(results.text(),/across readings/);
type('Борухъ Янкелевичъ Гукайло');assert.deepEqual(keys(),['619-108']);
assert(!results.text().includes('across readings'));
const trials=nodes.choices.children;
assert.deepEqual(trials.map(b=>b.textContent),['Row 194','Row 195','Row 196','Row 201','Row 212','Row 217','Reset trial']);
for(const b of trials.slice(0,6)){
 b.onclick();
 assert.deepEqual(nodes.sums.children[2].children.slice(1).map(x=>x.textContent),['76','82','158']);
 assert.equal(trials.filter(t=>t['aria-pressed']==='true').length,1);
}
trials.at(-1).onclick();
assert.deepEqual(nodes.sums.children[2].children.slice(1).map(x=>x.textContent),['71','87','158']);
assert.match(nodes.changed.textContent,/row 201 from 1 \/ 7 to 6 \/ 2/);
