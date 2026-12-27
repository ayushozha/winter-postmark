import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {sortLetter,bars,items} from './sort.mjs'
const run=JSON.parse(readFileSync(new URL('./assets/recorded.json',import.meta.url)))
test('Postmark matches the Dapr receipt and the output of the fork',()=>{
 assert.equal(run.status,'COMPLETED')
 assert.deepEqual(sortLetter(run.input),run.output)
 assert.deepEqual(run,JSON.parse(readFileSync(new URL('./workflow/recorded.json',import.meta.url))))
})
test('Every nonempty catalogue subset, reversed order, repeated items, all three scores',()=>{
 for(let subset=1; subset<16; subset++){
  const keep=items.filter((_,i)=>subset>>i&1), phrase=keep.map(q=>q[0]).reverse().join(' ')
  for(const [child,score] of [['Ada',92],['Bo',50],['Cy',31]]){
   const sample=sortLetter({child,letterId:'L-000012',text:phrase.toUpperCase()+' '+phrase})
   assert.deepEqual(sample.wishes,keep.map(k=>k[1]))
   assert.equal(sample.niceScore,score)
   assert.equal(sample.giftCode,(score>=70?'GIFT-'+keep[0][1]:'COAL')+'-000012')
  }
 }
})
test('No invented scores, gifts or suffixes',()=>{
 for(const change of [{child:'constructor'},{letterId:'0042'},{letterId:'L-4A'},{text:'tea'}])assert.throws(()=>sortLetter({...run.input,...change}))
})
test('Ticket digit bars always have two quiet zones and framing symbols',()=>{
 for(const num of ['0','0042','87022938']){
  const k=bars(num)
  assert.equal(k.d.match(/M/g).length,5*(num.length+2))
  assert.equal(k.width,23+16*(num.length+2))
 }
 assert.throws(()=>bars('x'))
})
