import fs from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const d=JSON.parse(await fs.readFile(new URL('./source.json',import.meta.url),'utf8'));
const dir=fileURLToPath(new URL('.',import.meta.url));
const wb=Workbook.create();
const sheets={};
for(const name of ['Combined',...d.models,'Inputs']) sheets[name]=wb.worksheets.add(name);
const nodes=['Receiving',...d.stations,'Shipping'];
const col=i=>String.fromCharCode(65+i);
const write=(s,a,v)=>s.getRange(a).values=[[v]];
const formula=(s,a,f)=>s.getRange(a).formulas=[[f]];
const fmt='#,##0.0;(#,##0.0);"–"';
function base(s,last=45){
 s.showGridLines=false;
 s.getRange(`A1:Q${last}`).format.font={name:'Arial',size:10,color:'#243247'};
 s.getRange(`A1:Q${last}`).format.rowHeight=22;
 s.getRange('A1:A45').format.columnWidth=15;
 s.getRange('B1:O45').format.columnWidth=10;
 s.getRange('A2:O2').format.font={name:'Arial',size:15,bold:true,color:'#17365D'};
}
function header(s,r){s.getRange(r).format={fill:'#17365D',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},horizontalAlignment:'center',verticalAlignment:'center'};}
const inp=sheets.Inputs;base(inp,45);inp.tabColor='#7393B3';
write(inp,'A2','Year 3 inputs and assumptions');
write(inp,'A4','Scrap multiplier');write(inp,'C4',.25);inp.getRange('C4').setNumberFormat('0%');
write(inp,'E4','0.25 = 75% lower scrap probabilities (current SPC plan).');
inp.getRange('A6:D9').values=[['Product','Good demand','', ''],...d.models.map(m=>[m,d.demand[m],null,null])];header(inp,'A6:B6');inp.getRange('B7:B9').setNumberFormat('#,##0');
inp.getRange('A12:D24').values=[['Workstation',...d.models],...d.stations.map(w=>[w,...d.models.map(m=>d.scrap[m][w])])];header(inp,'A12:D12');inp.getRange('B13:D24').setNumberFormat('0.0%');
inp.getRange('C4').format.fill='#FFF2CC';inp.getRange('B7:B9').format.fill='#FFF2CC';inp.getRange('B13:D24').format.fill='#FFF2CC';
inp.getRange('C4').dataValidation={rule:{type:'decimal',operator:'between',formula1:0,formula2:1}};
const notes=[
 'Sources and method',
 'Demand: lcd_sim/params.py, DEMAND[3] (Phase 1 report, Table 1.2.1).',
 'Base scrap: lcd_sim/params.py, SCRAP; source project-description_2026_fall.doc.',
 'Routing: precedence_diagram.png and lcd_sim/params.py, SEGMENTS / SEG_CHILDREN.',
 'SPC: phase_2_simulation/README.md, current Year 3 plan (scrap_scale = 0.25).',
 'Reference appearance: Presentation 510.pptx, slide 8. Values rebuilt from inputs.',
 'Each row is a workstation group, including all parallel machines at that station.',
 'Flows are expected annual part/subassembly transfers required to meet finished demand.',
 'Work backward from demand: required input = required good output / (1 − adjusted scrap).',
 'Before a split, use the maximum child requirement, consistent with station_factors().',
 'At the merge, one good item from each of 4-A, 5-A and 6-A feeds one assembly.',
 'M860 merges at 7-M; M970 and M1080 merge at 8-A and skip 7-M.',
 'Excludes scrap-bin moves, surplus branch items, rework, handling distances and tote trips.',
 'Split/merge totals count each moved component separately; totals are not finished units.',
 'Inputs in amber can be edited. Matrices and totals recalculate from these cells.'
];
notes.forEach((t,i)=>write(inp,`F${12+i}`,t));inp.getRange('F12:O12').format.font={bold:true};
inp.getRange('F12:O27').format.wrapText=false;

function matrix(s,name){
 base(s,48);write(s,'A2',`Year 3 from/to chart — ${name}`);
 write(s,'A3','Rows = FROM. Columns = TO. Thousands of part transfers per year.');
 write(s,'A4','SPC scrap multiplier');formula(s,'D4',"='Inputs'!C4");s.getRange('D4').setNumberFormat('0%');
 s.getRange('A6:P6').values=[['From / To',...nodes,'Total out']];header(s,'A6:P6');
 s.getRange('A7:A20').values=nodes.map(n=>[n]);s.getRange('A7:A20').format.font={bold:true};
 for(let i=0;i<14;i++){
  formula(s,`P${7+i}`,`=SUM(B${7+i}:O${7+i})`);
  for(let j=0;j<14;j++)write(s,`${col(j+1)}${i+7}`,0);
 }
 write(s,'A21','Total in');for(let j=0;j<15;j++)formula(s,`${col(j+1)}21`,`=SUM(${col(j+1)}7:${col(j+1)}20)`);
 s.getRange('B7:P21').setNumberFormat(fmt);
 s.getRange('B7:O20').conditionalFormats.add('colorScale',{colors:['#FFFFFF','#E4EEF7','#9DBFE1'],thresholds:['min','50%','max']});
 for(let i=0;i<14;i++)s.getRange(`${col(i+1)}${i+7}`).format.fill='#E7EBF0';
 s.getRange('P7:P21').format.fill='#EEF2F7';s.getRange('A21:P21').format.fill='#EEF2F7';s.getRange('A21:P21').format.font={bold:true};
 write(s,'A23','Three branches merge into one assembly. Incoming component totals can exceed outgoing assembly totals.');
 write(s,'A24','Quantities cover the station group, not each individual parallel machine. See Inputs for sources and method.');
}
for(const m of d.models){
 const s=sheets[m];matrix(s,m);
 const mi=d.models.indexOf(m),dc=col(mi+1),ir=7+mi;
 write(s,'A26','Annual station requirements');write(s,'A27','Year 3 good demand');formula(s,'D27',`='Inputs'!B${ir}`);s.getRange('D27').setNumberFormat('#,##0');
 s.getRange('A29:D41').values=[['Workstation','Base scrap','Adj. scrap','Required input'],...d.stations.map(w=>[w,null,null,null])];header(s,'A29:D29');
 s.getRange('D29').format.wrapText=true;s.getRange('A29:D29').format.rowHeight=30;
 const r=w=>30+d.stations.indexOf(w);
 for(const w of d.stations){formula(s,`B${r(w)}`,`='Inputs'!${dc}${13+d.stations.indexOf(w)}`);formula(s,`C${r(w)}`,`=B${r(w)}*'Inputs'!$C$4`);}
 const target=m==='M860'?'7-M':'8-A';
 const outputs={
  '12-M':'$D$27','11-A':`D${r('12-M')}`,'10-M':`D${r('11-A')}`,'9-M':`D${r('10-M')}`,'8-A':`D${r('9-M')}`,
  '7-M':m==='M860'?`D${r('8-A')}`:'0',
  '4-A':`D${r(target)}`,'5-A':`D${r(target)}`,'6-A':`D${r(target)}`,
  '3-A':`D${r('5-A')}`,'2-M':`MAX(D${r('3-A')},D${r('6-A')})`,'1-M':`MAX(D${r('2-M')},D${r('4-A')})`
 };
 for(const w of d.stations)formula(s,`D${r(w)}`,`=${outputs[w]}/(1-C${r(w)})`);
 s.getRange('B30:C41').setNumberFormat('0.00%');s.getRange('D30:D41').setNumberFormat('#,##0.0');
 const edges=[['Receiving','1-M'],['1-M','2-M'],['1-M','4-A'],['2-M','3-A'],['2-M','6-A'],['3-A','5-A'],['4-A',target],['5-A',target],['6-A',target],['8-A','9-M'],['9-M','10-M'],['10-M','11-A'],['11-A','12-M'],['12-M','Shipping']];
 if(m==='M860')edges.push(['7-M','8-A']);
 for(const [a,b]of edges){const cell=`${col(nodes.indexOf(b)+1)}${nodes.indexOf(a)+7}`;formula(s,cell,b==='Shipping'?'=$D$27/1000':`=D${r(b)}/1000`);}
 write(s,'F29','Required input accounts for scrap at this station and downstream.');
 write(s,'F30','Branch transfer quantities equal the next station’s required input.');
 write(s,'F31','Each merge branch transfers the assembly entry requirement.');
 write(s,'F32','7-M is used only by M860. A dash represents zero flow.');
}
const sum=sheets.Combined;matrix(sum,'all three products');sum.tabColor='#17365D';
for(let i=0;i<14;i++)for(let j=0;j<14;j++){const a=`${col(j+1)}${i+7}`;formula(sum,a,`=SUM('M860'!${a},'M970'!${a},'M1080'!${a})`);}
write(sum,'A26','Outbound transfers by workstation and product');
sum.getRange('A28:E42').values=[['From',...d.models,'Combined'],...nodes.map(n=>[n,null,null,null,null])];header(sum,'A28:E28');
for(let i=0;i<14;i++){for(let k=0;k<3;k++)formula(sum,`${col(k+1)}${i+29}`,`='${d.models[k]}'!P${i+7}`);formula(sum,`E${i+29}`,`=SUM(B${i+29}:D${i+29})`);}
sum.getRange('B29:E42').setNumberFormat(fmt);
write(sum,'G28','Thousands of transfers per year.');write(sum,'G29','Combined matrix is the cell-by-cell sum of the three product matrices.');
write(sum,'G30','Receiving and Shipping provide boundary flows around the 12 stations.');

wb.recalculate();
// Independent comparison with the existing simulation requirement calculation.
for(const m of d.models){
 const actual=sheets[m].getRange('D30:D41').values.flat();
 d.stations.forEach((w,i)=>{if(Math.abs(Number(actual[i])-(d.expected[m][w]||0))>1e-6)throw Error(`${m} ${w} requirement mismatch ${actual[i]}`);});
}
const before=Number(sum.getRange('O19').values[0][0]);
inp.getRange('B7').values=[[d.demand.M860+1000]];wb.recalculate();
const after=Number(sum.getRange('O19').values[0][0]);if(Math.abs(after-before-1)>1e-8)throw Error('Demand sensitivity failed');
inp.getRange('B7').values=[[d.demand.M860]];wb.recalculate();
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:20},maxChars:2000});console.log(errors.ndjson);
console.log((await wb.inspect({kind:'region',sheetId:'Combined',range:'A17:P21',maxChars:2200,tableMaxCols:16})).ndjson);
for(const name of ['Combined',...d.models,'Inputs']){
 const preview=await wb.render({sheetName:name,range:name==='Inputs'?'A1:Q28':`A1:P${name==='Combined'?43:42}`,scale:1.3,format:'png'});
 await fs.writeFile(`${dir}/${name}.png`,new Uint8Array(await preview.arrayBuffer()));
}
const out=await SpreadsheetFile.exportXlsx(wb);await out.save(`${dir}/year3_from_to_charts.xlsx`);
console.log('Saved year3_from_to_charts.xlsx');
