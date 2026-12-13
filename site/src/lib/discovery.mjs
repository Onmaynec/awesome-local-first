export const normalize = value => String(value??'').normalize('NFKC').toLowerCase().replace(/ё/g,'е');
export const matches = (haystack, words) => words.every(word => normalize(haystack).includes(word));
export function cleanIds(value, valid, limit){return Array.isArray(value)?[...new Set(value.filter(id=>typeof id==='string'&&valid.has(id)))].slice(0,limit):[];}
export function toggleId(ids,id,limit){return ids.includes(id)?ids.filter(v=>v!==id):ids.length<limit?[...ids,id]:[...ids];}
export function sortEntries(entries,mode){return [...entries].sort((a,b)=>{if(mode==='recent'){const date=e=>Date.parse(e.github?.pushed_at||'')||0;const diff=date(b)-date(a);if(diff)return diff;}return (mode==='za'?-1:1)*a.name.localeCompare(b.name,'en')||a.id.localeCompare(b.id);});}
export function csvCell(value){let s=String(value??'');if(/^[\s\uFEFF]*[=+@-]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"';}
export function exportRows(entries,categories,lang){return entries.map(e=>({id:e.id,name:e.name,category:categories.find(c=>c.id===e.category)?.[lang]||e.category,description:e.description[lang],license:e.license,crdt:e.crdt,sync:e.sync[lang],status:e.status,url:e.url,source:e.source,last_activity:e.github?.pushed_at||''}));}
