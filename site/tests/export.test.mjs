import test from 'node:test';
import assert from 'node:assert/strict';
import {csvCell,toCsv,exportRows,FIELDS} from '../src/lib/export.mjs';
test('quotes and escapes CSV',()=>{assert.equal(csvCell('a,"b"'),'"a,""b"""');assert.equal(csvCell('a\nb'),'"a\nb"')});
test('neutralizes spreadsheet formulas including leading whitespace',()=>{for(const value of ['=1+1','+1','-1','@SUM(A1)','  =1','\t=1','\uFEFF=1'])assert.equal(csvCell(value)[1],"'");assert.equal(csvCell('ordinary'),'"ordinary"')});
test('uses fixed columns and UTF-8 BOM',()=>{const csv=toCsv([{id:'a',name:'Тест'}]);assert.ok(csv.startsWith('\uFEFF'+FIELDS.map(csvCell).join(',')+'\r\n'));assert.ok(csv.includes('"Тест"'))});
test('localized export preserves input order',()=>{const entry=id=>({id,name:id,category:'x',description:{en:'en',ru:'ru'},sync:{en:'sync',ru:'синхр'},license:'MIT',crdt:'no',status:'active',url:'https://example.com',source:'https://example.com'});const rows=exportRows([entry('b'),entry('a')],[{id:'x',en:'X',ru:'Х'}],'ru');assert.deepEqual(rows.map(x=>x.id),['b','a']);assert.equal(rows[0].category,'Х');assert.equal(rows[0].description,'ru')});
