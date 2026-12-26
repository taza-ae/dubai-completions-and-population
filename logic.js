const start=Math.min(+v.a,+v.b),end=Math.max(+v.a,+v.b)
const years=data.filter(r=>r.year===start||r.year===end||(v.mode==='span'&&r.year>start&&r.year<end))
const sum=key=>years.reduce((s,r)=>s+r[key],0), units=sum('project_units'), base=sum(v.den)
const label=v.den==='net_change'?'Net increase':'Starting population'
view([['Project units',f(units)],[label+(years.length>1?' · sum':''),f(base)],['Units per 1,000',f(1000*units/base,1)]],
 'Years included are '+years.map(r=>r.year).join(', ')+'. The rate uses the sum of units divided by the sum of '+(v.den==='net_change'?'the annual net increases':'each year’s starting population')+'. Declared project units include some non-residential uses. The ratio cannot identify unmet housing demand.',
 ['Year','Finished projects','Units',label,'Per 1,000'],years.map(r=>[r.year,f(r.finished_projects),f(r.project_units),f(r[v.den]),f(1000*r.project_units/r[v.den],1)]),end)
