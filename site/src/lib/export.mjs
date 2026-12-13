// Export adapted from the alternative discovery implementation in PR #14.
export const FIELDS=['id','name','category','description','license','crdt','sync','status','url','source','last_activity'];
export function csvCell(value){let s=String(value??'');if(/^[\s\uFEFF]*[=+@-]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"';}
export function exportRows(entries,categories,lang){return entries.map(e=>({id:e.id,name:e.name,category:categories.find(c=>c.id===e.category)?.[lang]||e.category,description:e.description[lang],license:e.license,crdt:e.crdt,sync:e.sync[lang],status:e.status,url:e.url,source:e.source,last_activity:e.github?.pushed_at||''}));}
export function toCsv(rows){return '\uFEFF'+[FIELDS.map(csvCell).join(','),...rows.map(row=>FIELDS.map(k=>csvCell(row[k])).join(','))].join('\r\n')+'\r\n';}
