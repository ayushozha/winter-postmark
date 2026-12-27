export const items=[['bicycle','BIK'],['chemistry set','CHM'],['kite','KIT'],['puppy','PUP']]
const scores=new Map([['Ada',92],['Bo',50],['Cy',31]])
export function sortLetter({letterId,child,text}){
 if(!/^L-[0-9]{1,8}$/.test(letterId))throw Error('Use L- followed by one to eight digits.')
 if(!scores.has(child))throw Error('Choose a sender on the list.')
 const wishes=items.filter(([k])=>text.toLowerCase().includes(k)).map(([,v])=>v)
 if(!wishes.length)throw Error('Include a bicycle, chemistry set, kite or puppy to get a match.')
 const niceScore=scores.get(child)
 const giftCode=(niceScore>=70?'GIFT-'+wishes[0]:'COAL')+'-'+letterId.slice(2)
 return {child,letterId,wishes,niceScore,giftCode}
}
// Code 39 digit subset. Set bits are wide elements. '*' frames each label.
export function bars(num){
 if(!/^\d{1,8}$/.test(num))throw Error('Use one to eight digits.')
 const table=[52,289,97,352,49,304,112,37,292,100]
 let x=12,d=''
 for(const c of '*'+num+'*'){
  const pattern=c==='*'?148:table[Number(c)]
  for(let i=8;i>=0;i--){
   const w=(pattern>>i)&1?3:1
   if(i%2===0)d+='M'+x+' 0h'+w+'v30h-'+w+'z'
   x+=w
  }
  x++
 }
 return {d,width:x+11}
}
