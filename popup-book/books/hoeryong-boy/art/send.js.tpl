await new Promise(r=>setTimeout(r,1500));
const t=__T__;
const ed=document.querySelector('.ProseMirror[contenteditable=true]');
ed.focus();document.execCommand('selectAll',false);document.execCommand('delete',false);
await new Promise(r=>setTimeout(r,300));
document.execCommand('insertText',false,t);
await new Promise(r=>setTimeout(r,800));
const got=ed.innerText.trim();
if(got!==t.trim()){'MISMATCH '+got.length+' vs '+t.length}else{
const b=[...document.querySelectorAll('button')].find(b=>/send/i.test((b.getAttribute('aria-label')||'')+(b.dataset.testid||''))||b.id==='composer-submit-button');
b?(b.click(),'sent'):'nobutton'}
