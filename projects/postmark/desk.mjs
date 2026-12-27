import {sortLetter,items,bars} from './sort.mjs'
const el=id=>document.getElementById(id)
const say=(id,v)=>el(id).textContent=v
const tag=(name,txt)=>Object.assign(document.createElement(name),{textContent:txt})
let actual,sim=false,receipt
function letter({text,child}){
 const full=el('letter')
 const [hi,words]=text.split(', I would like ')
 const mid=words.split('. Love,')[0],p=tag('p','I would like ')
 for(const [i,s] of mid.split(/(bicycle|chemistry set|kite|puppy)/gi).entries()){
  p.append(i%2?tag('mark',s):document.createTextNode(s))
 }
 p.append('.')
 full.replaceChildren(tag('p',hi+','),p,tag('p','Love, '+child))
}
function draw(data){
 receipt=data
 const out=data.output
 const {letterId,child,wishes,niceScore,giftCode}=out
 say('title','Letter '+letterId)
 say('state',sim?'Simulation':'Completed')
 el('state').classList.toggle('sim',sim)
 el('saveJSON').disabled=false
 el('tags').replaceChildren(...wishes.map(code=>{
  const span=tag('span',code),term=items.find(pair=>pair[1]===code)[0]
  span.title=term
  span.setAttribute('aria-label',code+' · '+term)
  return span
 }))
 const lead=items.find(v=>v[1]===wishes[0])[0]
 say('rule',lead[0].toUpperCase()+lead.slice(1)+' is the first matching item in catalogue order.')
 say('score',niceScore)
 say('who',child+'’s score')
 el('bar').style.width=niceScore+'%'
 say('result',niceScore>=70?'Gift code':'Below 70')
 say('code',giftCode)
 const digits=letterId.slice(2)
 say('digits',digits)
 const {d,width}=bars(digits)
 el('barcode').setAttribute('viewBox','0 0 '+width+' 30')
 el('barcode').firstChild.setAttribute('d',d)
 say('run',sim?'Local rules only':'3 activities · 12 events')
 say('details',sim?'Simulation only · Nothing sent':'Dapr OSS · '+data.instance)
 say('feedback','')
}
function dirty(){
 if(!sim)return
 receipt=null
 el('saveJSON').disabled=true
 say('state','Unsaved edits')
 say('feedback','Sort the letter to update the result.')
 say('run','Previous result')
}
function test(move=false){
 const input={child:el('child').value,letterId:el('number').value.trim(),text:el('words').value}
 try{
  draw({status:'SIMULATION',input,output:sortLetter(input)})
  if(move&&matchMedia('(max-width:870px)').matches)el('tags').scrollIntoView({block:'center'})
 }catch(e){dirty();say('feedback',e.message)}
}
function mode(value){
 sim=value
 el('saved').setAttribute('aria-pressed',String(!sim))
 el('sandbox').setAttribute('aria-pressed',String(sim))
 el('envelope').hidden=sim
 el('edit').hidden=!sim
 el('history').hidden=sim
 if(sim)test()
 else draw(actual)
}
el('saveJSON').onclick=()=>{
 if(!receipt)return
 const a=document.createElement('a')
 a.download=(sim?'simulation-':'recorded-')+receipt.input.letterId+'.json'
 a.href=URL.createObjectURL(new Blob([JSON.stringify(receipt,null,2)],{type:'application/json'}))
 a.click()
 setTimeout(()=>URL.revokeObjectURL(a.href),1500)
}
el('history').onclick=()=>{el('evidence').showModal();el('evidence').scrollTo(0,0)}
el('close').onclick=()=>el('evidence').close()
el('edit').oninput=dirty
el('edit').onsubmit=e=>{e.preventDefault();test(true)}
for(const [name] of items){
 const b=tag('button','+ '+name)
 b.type='button'
 b.onclick=()=>{
  const s=el('words'),v=s.value.trim()
  if(v.length+name.length+2>420){say('feedback','Shorten the message to add this wish.');return}
  s.value=v?v+' '+name+'.':name+'.'
  dirty()
 }
 document.querySelector('.matches').append(b)
}
try{
 const response=await fetch('assets/recorded.json')
 if(!response.ok)throw Error('Receipt missing')
 actual=await response.json()
 if(actual.status!=='COMPLETED'||actual.output.giftCode!==sortLetter(actual.input).giftCode)throw Error('Invalid run')
 letter(actual.input)
 say('runLabel',actual.instance+' · 27 Dec 2026 · Dapr Dev Dashboard')
 el('saved').onclick=()=>mode(false)
 el('sandbox').onclick=()=>mode(true)
 mode(false)
}catch{
 say('state','Run unavailable')
 say('details','Reload to retrieve the saved run.')
 el('saved').disabled=el('history').disabled=true
 el('sandbox').onclick=()=>mode(true)
}
