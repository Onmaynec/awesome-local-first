import test from 'node:test';
import assert from 'node:assert/strict';
import {normalize,matches,cleanIds,toggleId,csvCell,exportRows,sortEntries} from '../src/lib/discovery.mjs';
test('bilingual search handles Unicode and all words',()=>{assert(matches('Ёлка SQLite', ['елка','sqlite']));assert(!matches('SQLite',['sqlite','postgres']));assert.equal(normalize('ＡＢ'),'ab')});
test('stored selections remove unknown, duplicate, and excess ids',()=>{assert.deepEqual(cleanIds(['a','a','x','b'],new Set(['a','b']),1),['a']);assert.deepEqual(cleanIds(null,new Set(),4),[])});
test('comparison limit and toggle',()=>{assert.deepEqual(toggleId(['a','b'],'c',2),['a','b']);assert.deepEqual(toggleId(['a','b'],'a',2),['b'])});
test('CSV escapes quotes and blocks formulas',()=>{assert.equal(csvCell('x,"y"'),'"x,""y"""');assert.equal(csvCell(' =2+2'),'"\' =2+2"');assert.equal(csvCell('@SUM(1)'),'"\'@SUM(1)"')});
test('sort is stable and missing activity sorts last',()=>{const a={id:'a',name:'Alpha'},b={id:'b',name:'Beta',github:{pushed_at:'2026-01-01'}};assert.deepEqual(sortEntries([a,b],'recent'),[b,a]);assert.deepEqual(sortEntries([b,a],'az'),[a,b]);assert.deepEqual(sortEntries([a,b],'za'),[b,a])});
test('export uses selected language and preserves source',()=>{const e={id:'a',name:'A',category:'cat',description:{en:'English',ru:'Русский'},sync:{en:'None',ru:'Нет'},license:'MIT',crdt:'no',status:'active',url:'https://example.org',source:'https://example.org/source'};const row=exportRows([e],[{id:'cat',ru:'Категория'}],'ru')[0];assert.equal(row.description,'Русский');assert.equal(row.category,'Категория');assert.equal(row.source,e.source)});
