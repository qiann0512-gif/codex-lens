function check(ok){if(!ok)throw Error('Dashboard assertion failed')}
for(let j=0;j<3;j++)for(let k=0;k<3;k++)for(let l=0;l<5;l++){
 $('range').selectedIndex=j;$('unit').selectedIndex=k;$('order').selectedIndex=l
 draw();$('lang').onclick()
 check(filtered.length>0&&!$('bars').innerHTML.includes('NaN'))
}
for(let i=0;i<2;i++){
 $('lang').onclick()
 let csv=[labels,...filtered].map(x=>x.join(',')).join('\r\n')
 check(JSON.stringify(parseCSV('\uFEFF'+csv).rows)===JSON.stringify(filtered))
 check(parseCSV(labels.slice(0,7).join(',')+'\n2026-01-01,1,2,3,4,2,6').rows[0][9]===2)
 for(let invalid of ['2026-01-01,1,2,3,4,2,6,1,2,0','2026-02-31,1,2,3,4,2,6','2026-01-01,=1,2,3,4,2,6','2026-01-01,1,2,3,1,2,6','']){
  let rejected=false
  try{parseCSV(labels.join(',')+'\n'+invalid)}catch{rejected=true}
  check(rejected)
 }
}
let count=filtered.length
$('inspect').onclick()
check(focusDay&&filtered.length&&filtered.every(x=>x[0]===focusDay))
$('clear').onclick()
check(!focusDay&&filtered.length===count)
data={end:'2026-01-01',rows:[],skipped:0,empty:0,malformed:0}
draw()
check($('inspect').disabled&&!filtered.length)
const sample = stats([['2026-01-01',4,2,500,4,2,600000],['2026-01-01',3,1,60,3,0,3]])
check(sample.days===1 && sample.total===10 && sample.share===60 && sample.repeats===2 && sample.peak===600000)
check(stats([]).share===0)
