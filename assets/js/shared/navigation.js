(() => {
const menu=document.querySelector('.menu-toggle'),nav=document.querySelector('.navigation');
const subs=[...document.querySelectorAll('.nav-item.has-sub')];
function setSub(item,open){item.classList.toggle('is-sub-open',open);if(open)item.classList.remove('is-dismissed');item.querySelector('.sub-toggle').setAttribute('aria-expanded',String(open))}
function closeSubs(except){subs.forEach(i=>{if(i!==except)setSub(i,false)})}
function closeMenu(){menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Otvoriť menu');nav.classList.remove('is-open');closeSubs()}
menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));menu.setAttribute('aria-label',open?'Zatvoriť menu':'Otvoriť menu');nav.classList.toggle('is-open',open)});
subs.forEach(item=>{
 item.querySelector('.sub-toggle').addEventListener('click',e=>{e.stopPropagation();const open=!item.classList.contains('is-sub-open');closeSubs(item);setSub(item,open)});
 item.addEventListener('mouseleave',()=>{item.classList.remove('is-dismissed');if(window.matchMedia('(hover:hover) and (min-width:761px)').matches)setSub(item,false)});
 item.addEventListener('focusout',e=>{if(!item.contains(e.relatedTarget)){setSub(item,false);item.classList.remove('is-dismissed')}});
});
nav.addEventListener('click',event=>{if(event.target.closest('a'))closeMenu()});
document.addEventListener('click',event=>{if(!event.target.closest('.nav-item.has-sub'))closeSubs()});
document.addEventListener('keydown',event=>{if(event.key==='Escape'){const open=subs.find(i=>i.classList.contains('is-sub-open')||i.contains(document.activeElement));closeMenu();if(open){open.classList.add('is-dismissed');open.querySelector('.nav-parent').focus()}}});
})();
